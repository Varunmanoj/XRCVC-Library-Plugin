import json
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
import build_directory as release


class DirectoryReleaseTests(unittest.TestCase):
    def setUp(self):
        version = release.package.load_json(release.SOURCE/'plugin.json')['version']
        self.directory = ROOT/'release-archives/directory'
        self.upload = self.directory/f'xrcvc-library-chatgpt-directory-{version}.zip'
        self.muse = self.directory/f'xrcvc-library-meta-muse-{version}.zip'

    def test_public_upload(self):
        with ZipFile(self.upload) as z:
            self.assertIsNone(z.testzip())
            self.assertFalse(any(name.startswith('.') for name in z.namelist()))
            self.assertEqual(sum(path.endswith('/SKILL.md') for path in z.namelist()), 15)
            plugin = json.loads(z.read('plugin.json'))
            settings = plugin['extensions']['com.openai']
            self.assertNotIn('apps',plugin)
            self.assertNotIn('apps',settings)
            self.assertEqual(settings['publication']['countries'],['IN'])
            self.assertEqual(settings['interface']['developerName'],plugin['author']['name'])
            for field in ('composerIcon','logo','logoDark'):
                self.assertIn(settings['interface'][field].removeprefix('./'), z.namelist())
            mcp = json.loads(z.read('mcp.json'))
            server = mcp['mcpServers']['xrcvc-library']
            ext = server.pop('extensions')
            self.assertEqual(mcp,release.package.load_json(release.SOURCE/'mcp.json'))
            self.assertEqual(ext, {'com.openai':{'auth':{
                'type':'mixed','client':{'mode':'dcr'},
                'authorizationUrl':release.BASE+'/oauth/authorize',
                'registrationUrl':release.BASE+'/oauth/register',
                'tokenUrl':release.BASE+'/oauth/token'}}})
            self.assertEqual(server, {'type':'streamable-http','url':release.ENDPOINT})

    def test_muse_inventory_and_rejections(self):
        with ZipFile(self.muse) as z:
            self.assertIsNone(z.testzip())
            self.assertEqual(json.loads(z.read('listing.json'))['connection'],'Existing MCP')
            guide = json.loads(z.read('tools.json'))
            self.assertEqual(sum(t['access']=='Public' for t in guide['tools']),27)
            self.assertEqual(sum(t['classification']=='Sensitive write' for t in guide['tools']),44)
            listing = release.package.load_json(ROOT/'directory/listing.json')
            self.assertEqual(listing['review'],json.loads(z.read('review-cases.json')))
            live = {'result':json.loads(z.read('tools.json'))}
            release.verify(guide,live,listing)
            live['result']['tools'][0]['inputSchema'] = {}
            with self.assertRaisesRegex(ValueError,'inputSchema'):
                release.verify(guide,live,listing)
            live['result']['tools'].pop()
            with self.assertRaisesRegex(ValueError,'inventory'):
                release.verify(guide,live,listing)

    def test_private_files_never_enter_public_archive(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp)/'public.zip'
            for candidate in ({'.app.json':b'{}'},{'plugin.json':b'asdk_app_example'}):
                with self.assertRaises(ValueError):
                    release.archive(path,candidate)
                self.assertFalse(path.exists())
