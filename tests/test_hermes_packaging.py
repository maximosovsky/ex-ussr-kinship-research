"""Hermes adapter packaging tests; no network or private case material."""
import re
import subprocess
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class HermesPackagingTests(unittest.TestCase):
    def test_discovery_frontmatter(self):
        text = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        self.assertTrue(text.startswith('---\n'))
        description = re.search(r'^description: "([^"]+)"$', text, re.M).group(1)
        self.assertLessEqual(len(description), 60)
        self.assertTrue(description.startswith('Use when '))
        self.assertIn('## When to Use', text)
        self.assertIn('name: ex-ussr-kinship-research', text)

    def test_preserved_upstream_entrypoint(self):
        text = (ROOT / 'references/upstream-workflow.md').read_text(encoding='utf-8')
        self.assertIn('version: "1.73.0"', text)
        original = subprocess.check_output(['git', 'show', '12c8b85925f97a1ca6a239d1e6b0e76ebb4e36b8:SKILL.md'], cwd=ROOT)
        self.assertEqual(text.replace('\r\n', '\n'), original.decode('utf-8').replace('\r\n', '\n'))

    def test_entrypoint_paths_exist(self):
        text = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        for item in re.findall(r'`((?:references|scripts|assets)/[^`]+)`', text):
            if item.endswith('/'):
                continue
            self.assertTrue((ROOT / item).exists(), item)

    def test_upstream_resource_paths_resolve_from_skill_root(self):
        text = (ROOT / 'references/upstream-workflow.md').read_text(encoding='utf-8')
        for item in re.findall(r'`((?:references|scripts|assets)/[^`]+)`', text):
            if '…' in item or item.endswith('/'):
                continue
            self.assertTrue((ROOT / item).exists(), item)

    def test_mit_attribution_preserved(self):
        original = (ROOT / 'LICENSE').read_bytes()
        self.assertEqual(original, (ROOT / 'references/LICENSE.txt').read_bytes())
        self.assertIn(b'Denis Shiryaev', original)

    def test_hermes_runtime_and_safety_mapping(self):
        text = (ROOT / 'SKILL.md').read_text(encoding='utf-8')
        for term in ('browser_exec', 'browser_vault', 'vision_analyze', 'delegate_task', 'clarify', 'desktop_preview', 'MEDIA:', 'independence_group', 'read back', 'outside'):
            self.assertIn(term, text)
        self.assertIn('do not automate solving', text)
        self.assertIn('only on explicit request', text)


if __name__ == '__main__':
    unittest.main()
