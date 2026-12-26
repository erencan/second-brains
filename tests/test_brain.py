import contextlib
import datetime as dt
import io
import re
import sys
import tempfile
import unittest
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))
import brain  # noqa: E402

TODAY = dt.date(2026, 3, 8)


class Vault(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.dir = Path(self.tmp.name)

    def write(self, rel, text="", date="2026-03-07", **meta):
        path = self.dir / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        head = "".join(f"{k.replace('_', '-')}: {v}\n" for k, v in {"date": date, **meta}.items())
        path.write_text(f"---\n{head}---\n\n{text}\n", encoding="utf-8")

    def check(self, **config):
        return brain.examine(self.dir, {**brain.DEFAULTS, **config}, TODAY)

    def items(self, key, **config):
        return self.check(**config)["checks"][key]["items"]


class Doctor(Vault):
    def test_healthy_vault_scores_100(self):
        self.write("a.md", "[[b]]")
        self.write("b.md", "[a](a.md)")
        self.assertEqual(self.check()["score"], 100)

    def test_any_problem_keeps_the_score_under_100(self):
        for i in range(400):
            self.write(f"n{i}.md", f"[[n{(i + 1) % 400}]]")
        self.write("n0.md", "[[n1]]", date="2020-01-01")
        self.assertEqual(self.check()["score"], 99)

    def test_empty_folder_has_no_score(self):
        self.assertIsNone(self.check()["score"])

    def test_old_inbox_notes_are_reported_and_new_ones_are_not(self):
        self.write("inbox/old.md", date="2026-02-01")
        self.write("inbox/new.md")
        self.assertEqual(self.items("inbox"), ["inbox/old.md"])

    def test_raw_files_without_a_summary_are_reported(self):
        for name in ("2026-02-01-read.txt", "2026-02-01-missed.pdf"):
            (self.dir / "raw").mkdir(exist_ok=True)
            (self.dir / "raw" / name).write_text("[[nowhere]]")
        self.write("wiki/read.md", source="raw/2026-02-01-read.txt")
        self.assertEqual(self.items("inbox", raw=["raw"]), ["raw/2026-02-01-missed.pdf"])
        self.assertEqual(self.items("broken", raw=["raw"]), [])

    def test_orphans_and_index_mode(self):
        self.write("a.md", "[[b]]")
        self.write("b.md")
        self.write("c.md")
        self.write("index.md", "[[c]]")
        self.assertEqual(self.items("orphans"), ["c.md"])
        self.assertEqual(self.items("orphans", links="index"), [])
        self.assertIsNone(self.check(links="off")["checks"]["orphans"]["health"])

    def test_links(self):
        self.write("a.md", "[[Gone]] [x](sub/b.md#part) [[sub/b|b]] [w](https://x.org/a.md) "
                           "[y](my%20note.md) `[[code]]`\n```\n[[code]]\n```")
        self.write("sub/b.md", "[up](../a.md)")
        self.write("my note.md")
        self.assertEqual(self.items("broken"), ["a.md -> Gone"])

    def test_wrong_folder_is_a_broken_link(self):
        self.write("a.md", "[[wrong/b]]")
        self.write("right/b.md")
        self.assertEqual(self.items("broken"), ["a.md -> wrong/b"])

    def test_reviewed_date_resets_staleness(self):
        self.write("a.md", date="2024-01-01")
        self.write("b.md", date="2024-01-01", reviewed="2026-03-01")
        self.assertEqual(self.items("stale"), ["a.md"])

    def test_unknown_source_counts_as_missing(self):
        self.write("s/a.md", source="unknown")
        self.write("s/b.md", source="a book")
        self.write("s/c.md")
        self.write("free.md")
        self.assertEqual(self.items("sources", sourced=["s"]), ["s/a.md", "s/c.md"])

    def test_conflicts(self):
        self.write("a.md", conflicts_with="b")
        self.assertEqual(self.items("conflicts"), ["a.md"])

    def test_card_is_valid_and_holds_no_note_names(self):
        self.write("inbox/secret-diagnosis.md", date="2020-01-01")
        svg = brain.card({**self.check(), "brain": "<b>&"})
        ET.fromstring(svg)
        self.assertNotIn("secret", svg)

    def test_bad_config_is_explained(self):
        with self.assertRaises(SystemExit):
            brain.config_from("---\nbrain: x\ninbox_days: soon\n---\n")


class Install(Vault):
    def run_main(self, *args):
        out = io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(io.StringIO()):
            brain.main(list(map(str, args)))
        return out.getvalue()

    def test_install_then_doctor_uses_the_installed_rules(self):
        self.run_main("install", "darwin", self.dir)
        self.assertEqual(brain.load_config(self.dir, None)["inbox"], ["notebook"])

    def test_install_never_overwrites(self):
        (self.dir / "CLAUDE.md").write_text("mine")
        self.assertIn("Kept your CLAUDE.md", self.run_main("install", "para", self.dir))
        self.assertEqual((self.dir / "CLAUDE.md").read_text(), "mine")
        before = (self.dir / "BRAIN.md").read_text()
        with self.assertRaises(SystemExit):
            self.run_main("install", "gtd", self.dir)
        self.assertEqual((self.dir / "BRAIN.md").read_text(), before)

    def test_doctor_changes_nothing(self):
        self.write("a.md", "[[x]]")
        before = {p: p.read_bytes() for p in self.dir.rglob("*")}
        self.run_main("doctor", self.dir)
        self.assertEqual(before, {p: p.read_bytes() for p in self.dir.rglob("*")})


class Gallery(unittest.TestCase):
    def test_every_brain_is_complete_and_short(self):
        self.assertEqual(len(brain.names()), 12)
        for name in brain.names():
            with self.subTest(name):
                folder = brain.BRAINS / name
                text = brain.brain_file(name).read_text(encoding="utf-8")
                meta, _ = brain.front_matter(text)
                self.assertEqual(meta["brain"], name)
                self.assertTrue(meta["about"])
                self.assertLessEqual(len(text.splitlines()), 100)
                self.assertIn("## House rules", text)
                self.assertIn("## Sources", (folder / "README.md").read_text(encoding="utf-8"))
                self.assertTrue((folder / "card.svg").is_file())

    def test_examples_are_healthy(self):
        for name in brain.names():
            with self.subTest(name):
                result = brain.examine(brain.BRAINS / name / "example", brain.load_config(ROOT, name), TODAY)
                problems = {k: c["items"] for k, c in result["checks"].items() if c["items"]}
                # Luhmann's example shows an unsettled conflict on purpose.
                expected = {"conflicts": ["slips/2a.md"]} if name == "luhmann" else {}
                self.assertEqual(problems, expected)

    def test_local_links_in_docs_work(self):
        docs = [*ROOT.glob("*.md"), *brain.BRAINS.glob("*/README.md")]
        for doc in docs:
            text = doc.read_text(encoding="utf-8")
            for target in re.findall(r'\]\(([^)\s]+)\)|(?:src|href)="([^"]+)"', text):
                target = (target[0] or target[1]).split("#")[0]
                if target and not re.match(r"[a-z]+:", target):
                    self.assertTrue((doc.parent / target).exists(), f"{doc.name}: {target}")


if __name__ == "__main__":
    unittest.main()
