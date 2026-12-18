"""Generate an accessible cross-host report from the reviewed connector guide."""
import csv
from html import escape
import io
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
ROLES = ('Member', 'Staff', 'Admin', 'Developer')


def matrix(guide, version):
    aliases = {n: n.replace('_', '_admin_', 1)
               for n in ('list_reports', 'get_combined_reports', 'get_report_table', 'get_report')}
    sites = {}
    for side in ('Member', 'Admin'):
        path = ROOT.parent / ('XRCVC-Library-Member' if side == 'Member' else 'XRCVC-Library-Admin-Console')
        web = path / 'src/webmcp'
        aliases.update(json.loads((web/'api-tool-contract.json').read_text())['existingMutations'])
        hints = json.loads((web/'write-hints.json').read_text())
        names = {t['name'] for t in json.loads((web/f'{side.lower()}-tool-manifest.json').read_text())['tools']}
        sites[side] = names, hints
    cols = ['MCP tool', 'WebMCP equivalent', 'Website', 'Library review', 'Access',
            'Potentially destructive', 'Open world', 'Idempotent']
    for role in ROLES:
        cols.extend([role+' read only', role+' read and write'])
    output = io.StringIO()
    writer = csv.writer(output, lineterminator='\n')
    writer.writerow(cols)
    articles = []
    for t in sorted(guide['tools'], key=lambda t:t['name']):
        name, access, action, hints = t['name'], t['access'], t['classification'], t['annotations']
        web_name = aliases.get(name, name)
        matches = [side for side,(names, _) in sites.items() if web_name in names]
        if not matches:
            raise ValueError(f'No website match for {name}')
        for side in matches:
            expected = {key:hints[key] for key in ('destructiveHint','openWorldHint')}
            expected['consequentialHint'] = action == 'Sensitive write'
            if sites[side][1].get(web_name) != (None if action == 'Read' else expected):
                raise ValueError(f'Website hints differ for {name}')
        flags = ['Yes' if hints[k] else 'No' for k in ('destructiveHint','openWorldHint','idempotentHint')]
        row = [name, web_name, ' and '.join(matches), action, access, *flags]
        for role in ROLES:
            ok = access == 'Public' or access.startswith('Authenticated') or role in access.split('/')
            row.extend(['Yes' if ok and action == 'Read' else 'No', 'Yes' if ok else 'No'])
        writer.writerow(row)
        articles.append(f'<article><h2>{escape(name)}</h2><p>{escape(t["description"])}</p><dl>'+
            ''.join(f'<dt>{key}</dt><dd>{escape(value)}</dd>' for key,value in zip(cols[1:8],row[1:8]))+
            '</dl><table><caption>Eligible roles for '+escape(name)+'</caption><thead><tr><th scope="col">Role</th><th scope="col">Read Only</th><th scope="col">Read and Write</th></tr></thead><tbody>'+
            ''.join(f'<tr><th scope="row">{role}</th><td>{row[8+i*2]}</td><td>{row[9+i*2]}</td></tr>' for i,role in enumerate(ROLES))+
            '</tbody></table></article>')
    page = f"""<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>XRCVC Library tool permissions</title><style>
:root{{color-scheme:light dark}}body{{max-width:47rem;margin:auto;padding:1rem;font:1rem/1.55 system-ui;overflow-wrap:anywhere}}
input{{font:inherit;width:100%;padding:.6rem;box-sizing:border-box}}article{{border-block-start:2px solid;padding-bottom:2rem}}
dl{{display:grid;grid-template-columns:1fr 1fr}}dt,th,label{{font-weight:bold}}dd{{margin:0}}table{{border-collapse:collapse;width:100%}}
td,th{{text-align:left;border:1px solid;padding:.45rem}}caption{{text-align:left;margin-bottom:.5rem}}:focus-visible{{outline:3px solid;outline-offset:3px}}
</style><main><h1>XRCVC Library tool permissions</h1>
<p>Plugin {escape(version)} · MCP {escape(guide['version'])} · ChatGPT, Codex, Claude, Gemini CLI, Meta Muse and website equivalents</p>
<p>The table for each tool shows XRCVC connection eligibility. A specific record, route or website page can have further requirements. The website uses your signed-in role. Personal tools stay limited to your own data.</p>
<p>Read retrieves information. Write covers personal cart edits and accessibility settings. Sensitive write calls for fresh confirmation. These are library instructions. Each host independently decides when to prompt.</p>
<p>Potentially destructive includes replacing data, removing it or sending a transaction. Open world means an outside destination can be supplied. Idempotent means repeating the action is expected to leave the same state.</p>
<label for="query">Filter by tool name, description or website action</label><input type="search" id="query">
<p role="status">{len(articles)} tools</p>{''.join(articles)}</main>
<script>const items=[...document.querySelectorAll('article')];
document.querySelector('input').addEventListener('input',e=>{{
 const q=e.target.value.trim().toLowerCase().replaceAll('_',' ');
 let count=0;
 for(const el of items){{
 const text=['h2','p','dd'].map(s=>el.querySelector(s).textContent).join(' ').replaceAll('_',' ').toLowerCase();
 el.hidden=!text.includes(q);if(!el.hidden)count++;
 }}
 document.querySelector('[role=status]').textContent=count+' of '+items.length+' tools';
}})</script></html>"""
    return {'csv':output.getvalue().encode(), 'html':page.encode()}
