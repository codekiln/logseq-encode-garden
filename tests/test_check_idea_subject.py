"""The pre-commit check that a new <Subject>/Idea/ page links its subject."""
from pathlib import Path
import os
import subprocess
import tempfile
import unittest

CHECK = Path(__file__).resolve().parents[1] / 'mise-tasks/logseq/check-idea-subject'


class CheckIdeaSubjectTests(unittest.TestCase):
    def setUp(self):
        cache = Path(os.environ.get('XDG_CACHE_HOME', Path.home() / '.cache'))
        cache.mkdir(parents=True, exist_ok=True)
        self.temp = tempfile.TemporaryDirectory(dir=cache)
        self.addCleanup(self.temp.cleanup)
        self.repo = Path(self.temp.name)
        subprocess.run(['git', 'init', '-q', str(self.repo)], check=True)
        (self.repo / 'pages').mkdir()

    def stage(self, name, text):
        path = self.repo / 'pages' / name
        path.write_text(text, encoding='utf-8')
        subprocess.run(['git', '-C', str(self.repo), 'add', str(path)], check=True)

    def run_check(self):
        return subprocess.run([str(CHECK)], cwd=self.repo, capture_output=True, text=True)

    def test_idea_filed_under_a_neighbours_namespace_fails(self):
        # From 2026-12-28: a macOS app idea filed under AI/Coding/Idea, linking
        # only a sibling idea and macOS pages.
        self.stage('AI___Coding___Idea___26___12___Insomnia.md',
                   'see-also:: [[MacOS/How To/Keep a Mac Awake with the Lid Closed]], '
                   '[[AI/Coding/Idea/26/12/Start-the-Terminal-Fleet-Fresh-Each-Day]]\n\n- # Insomnia\n')
        result = self.run_check()
        self.assertEqual(result.returncode, 1)
        self.assertIn('links nothing under [[AI/Coding]]', result.stderr)

    def test_idea_that_links_its_subject_passes(self):
        self.stage('MacOS___Idea___26___12___Insomnia.md',
                   'see-also:: [[MacOS/How To/Keep a Mac Awake with the Lid Closed]]\n\n- # Insomnia\n')
        self.assertEqual(self.run_check().returncode, 0)

    def test_child_page_of_an_idea_passes(self):
        self.stage('Rust___Idea___26___12___Remapper___Discussion.md', '- # Discussion\n')
        self.assertEqual(self.run_check().returncode, 0)

    def test_edit_to_an_existing_idea_passes(self):
        self.stage('Rust___Idea___Old.md', '- # Old\n')
        subprocess.run(['git', '-C', str(self.repo), '-c', 'user.name=t', '-c', 'user.email=t@t',
                        'commit', '-qm', 'old'], check=True)
        self.stage('Rust___Idea___Old.md', '- # Old, edited\n')
        self.assertEqual(self.run_check().returncode, 0)


if __name__ == '__main__':
    unittest.main()
