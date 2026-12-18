#!/usr/bin/env python3
"""Build offline directory handoffs from two public responses. No account or upload."""
import argparse
import hashlib
import json
import re
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED, ZipInfo

import permission_matrix
import validate_live_contract
import validate_package as package

ROOT = package.REPO_ROOT
SOURCE = package.PLUGIN_ROOT
RELEASE = ROOT / 'release-archives'
BASE = 'https://mcp.library.xrcvc.org'
ENDPOINT = BASE + '/mcp/authorize'


def encode(data):
    return (json.dumps(data, ensure_ascii=False, indent=2) + '\n').encode()


def verify(guide, response, listing):
    validate_live_contract.validate(package.load_json(ROOT / 'chatgpt-app-submission.json'), response)
    live = {t['name']: t for t in response['result']['tools']}
    if set(guide) != {'endpoint','version','tools'}:
        raise ValueError('Only the public connector guide can be packaged')
    if guide['endpoint'] != ENDPOINT or len(live) != len(guide['tools']) or set(live) != {t['name'] for t in guide['tools']}:
        raise ValueError('The public inventory or server address differs.')
    for tool in guide['tools']:
        name = tool['name']
        for field in ('inputSchema','outputSchema','annotations','securitySchemes','description'):
            if tool[field] != live[name][field]:
                raise ValueError(f'{name} differs in {field}')
        hints = tool['annotations']
        if not all(type(hints.get(k)) is bool for k in ('readOnlyHint','destructiveHint','openWorldHint')):
            raise ValueError(f'{name} has missing hints')
        if tool['classification'] not in ('Read','Write','Sensitive write') or (tool['classification']=='Read') != hints['readOnlyHint']:
            raise ValueError(f'{name} has inconsistent classification')
        public = any(s['type']=='noauth' for s in tool['securitySchemes'])
        if public != (tool['access']=='Public') or not tool['access']:
            raise ValueError(f'{name} has inconsistent authorization')
    if 'password' in live['create_admin_user']['inputSchema']['properties']:
        raise ValueError('Account creation must not ask for a password.')
    cases = listing['review']['test_cases']
    if len(cases['positive']) != 5 or len(cases['negative']) != 3:
        raise ValueError('Check the review cases.')
    for example in cases['positive']:
        if any(t.strip() not in live for t in example['tools_triggered'].split(',')):
            raise ValueError('Unknown review tool')
    prompts = listing['defaultPrompt']
    if (listing['publication']['countries'] != ['IN'] or len(listing['shortDescription']) > 30
            or not 1 <= len(prompts) <= 3 or any(not p.strip() or len(p)>128 or '\n' in p for p in prompts)):
        raise ValueError('Check listing metadata.')


def archive(path, files, public=True):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix('.tmp')
    with ZipFile(tmp, 'w') as z:
        for name, data in sorted(files.items()):
            if public and (name.startswith('.') or re.search(rb'asdk_app_|plugin_asdk|dev-[a-f0-9]{24}|BEGIN PRIVATE KEY|/Users/|Varunmanoj',data,re.I)):
                raise ValueError(f'Private reference in {name}')
            z.writestr(ZipInfo(name),data,compress_type=ZIP_DEFLATED)
    with ZipFile(tmp) as z:
        if z.testzip() or set(z.namelist()) != files.keys():
            raise ValueError('Archive verification failed')
    tmp.replace(path)
    print(path.name, len(files))
    return hashlib.sha256(path.read_bytes()).hexdigest()+'  '+path.name+'\n'


def build(guide, response):
    package.validate()
    listing = package.load_json(ROOT/'directory/listing.json')
    verify(guide,response,listing)
    manifest = package.load_json(SOURCE/'plugin.json')
    manifest.pop('repository',None)
    version = manifest['version']
    links = manifest['extensions']['org.xrcvc.library']
    interface = package.load_json(SOURCE/'.codex-plugin/plugin.json')['interface']
    review, publication = listing.pop('review'), listing.pop('publication')
    interface.update(links, **listing, developerName=manifest['author']['name'])
    interface.pop('screenshots',None)
    manifest['extensions']['com.openai'] = dict(interface=interface, review=review, publication=publication)
    mcp = package.load_json(SOURCE/'mcp.json')
    server = mcp['mcpServers']['xrcvc-library']
    if (server != {'url':ENDPOINT,'type':'streamable-http'} or 'apps' in manifest
            or set(mcp['mcpServers']) != {'xrcvc-library'} or set(mcp) != {'$schema','mcpServers'}):
        raise ValueError('Unexpected server or app binding')
    auth = dict(type='mixed',authorizationUrl=BASE+'/oauth/authorize',tokenUrl=BASE+'/oauth/token',
                registrationUrl=BASE+'/oauth/register',client={'mode':'dcr'})
    server['extensions'] = {'com.openai':{'auth':auth}}
    skills = {}
    for skill in package.EXPECTED_SKILLS:
        for pattern in ('SKILL.md','references/*.md','agents/openai.yaml','assets/*.png'):
            for f in (SOURCE/'skills'/skill).glob(pattern):
                if not f.resolve().is_relative_to(SOURCE.resolve()):
                    raise ValueError('Skill file outside plugin')
                skills[f.relative_to(SOURCE).as_posix()] = f.read_bytes()
    assets = {f.relative_to(SOURCE).as_posix(): f.read_bytes() for f in (SOURCE/'assets').glob('*.png')}
    icon = assets['assets/xrcvc-library-icon.png']
    if icon[16:24] != bytes.fromhex('0000020000000200'):
        raise ValueError('Muse needs a 512 pixel square icon')
    out = RELEASE/'directory'
    public = {'plugin.json':encode(manifest),'mcp.json':encode(mcp),**skills,**assets}
    reports = permission_matrix.matrix(guide, version)
    folder = ROOT / 'verification'
    folder.mkdir(exist_ok=True)
    for ext, contents in reports.items():
        (folder / f'tool-permissions-{version}.{ext}').write_bytes(contents)
    sums = archive(out/f'xrcvc-library-chatgpt-directory-{version}.zip',public)
    muse = dict(name=interface['displayName'],version=version,**listing,**links,
                contact=manifest['author']['email'],connection='Existing MCP',endpoint=ENDPOINT,
                transport='Streamable HTTP',documentation=BASE+'/connectors',definitions=BASE+'/connectors.json',
                authorization='Public catalog and OAuth with dynamic client registration and S256 PKCE for protected tools',
                scopes=['xrcvc.library','offline_access (optional)'])
    inventory = ['# XRCVC Library tools','','| Tool | Action | Access |','|---|---|---|']
    for tool in sorted(guide['tools'],key=lambda t:t['name']):
        inventory.append('| {name} | {classification} | {access} |'.format(**tool))
    kit = {'permissions.csv':reports['csv'],'listing.json':encode(muse),'tools.json':encode(guide),'review-cases.json':encode(review),
           'icon.png':icon,'TOOLS.md':('\n'.join(inventory)+'\n').encode(),
           'REVIEW.md':(ROOT/'directory/REVIEW.md').read_bytes(),'README.md':(ROOT/'directory/README.md').read_bytes()}
    sums += archive(out/f'xrcvc-library-meta-muse-{version}.zip',kit)
    (out/f'SHA256SUMS-{version}.txt').write_text(sums)
    claude = {n:(SOURCE/n).read_bytes() for n in ('.claude-plugin/plugin.json','.mcp.json')}
    archive(RELEASE/'claude'/f'xrcvc-library-claude-{version}.zip',{**claude,**skills,**assets},False)
    codex = {n:(SOURCE/n).read_bytes() for n in ('.codex-plugin/plugin.json','.mcp.json','.app.json','plugin.json','mcp.json','README.md')}
    archive(RELEASE/'codex'/f'xrcvclibrary-codex-portable-{version}.zip',{**codex,**skills,**assets},False)
    gemini = {'gemini-extension.json':(SOURCE/'gemini-extension.json').read_bytes(),**skills}
    archive(RELEASE/'gemini'/f'xrcvc-library-gemini-{version}.zip',{'xrcvclibrary/'+k:v for k,v in gemini.items()})


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('guide',type=Path)
    parser.add_argument('response',type=Path)
    args = parser.parse_args()
    build(package.load_json(args.guide),package.load_json(args.response))
