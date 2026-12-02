#!/usr/bin/env python3
"""``linter/skills/guide-sample-value/SKILL.md`` の契約テスト。

SKILL が載せる予約語の一覧が、判定が持つ一覧（``judgment.RESERVED_WORDS``）と一致すること、
案内だけの SKILL であること（script・Bash を呼ばない）、``description`` が名前の誤読を防ぐ内容を含むことを確かめる。

実行:
  python3 -m unittest tests.test_guide_sample_value_definition -v
"""

import re
import sys
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
SKILL_DIR = REPO_ROOT / "linter" / "skills" / "guide-sample-value"
SKILL_PATH = SKILL_DIR / "SKILL.md"

sys.path.insert(0, str(REPO_ROOT / "linter" / "skills" / "secret-linter" / "scripts"))

import judgment  # noqa: E402

#: SKILL の表の区分の列と、判定の一覧（RESERVED_WORDS）の区分の対応
CATEGORIES = {"人名": "person", "会社名": "company", "リソース名": "resource"}


def _frontmatter(text):
    match = re.match(r"---\n(.*?)\n---\n", text, re.DOTALL)
    return match.group(1) if match else ""


class GuideSampleValueDefinitionTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.text = SKILL_PATH.read_text(encoding="utf-8")
        cls.frontmatter = _frontmatter(cls.text)

    def _tables(self):
        """区分の列を持つ表の行を、表ごとに ``{区分: [語…]}`` にして返す。"""
        tables, current = [], {}
        for line in self.text.splitlines():
            row = re.match(r"\|\s*(人名|会社名|リソース名)\s*\|(.*)\|\s*$", line)
            if row:
                current[row.group(1)] = re.findall(r"`([^`]+)`", row.group(2))
            elif current:
                tables.append(current)
                current = {}
        if current:
            tables.append(current)
        return tables

    def test_name_matches_the_directory(self):
        self.assertRegex(self.frontmatter, rf"(?m)^name: {SKILL_DIR.name}$")

    def test_description_says_it_is_guidance_only_for_test_and_example_values(self):
        for phrase in ("テスト", "例示", "案内", "検査もしない"):
            with self.subTest(phrase=phrase):
                self.assertIn(phrase, self.frontmatter)

    def test_it_is_guidance_only(self):
        # script も Bash も呼ばない（検出・判定・書き換えをしない）
        self.assertNotIn("allowed-tools", self.frontmatter)
        self.assertNotIn("python3", self.text)
        self.assertNotIn(".py", self.text)

    def test_every_table_lists_exactly_the_reserved_words(self):
        expected = {k: list(judgment.RESERVED_WORDS[v]) for k, v in CATEGORIES.items()}
        tables = self._tables()
        self.assertGreaterEqual(len(tables), 2)
        for table in tables:
            self.assertEqual(table, expected)

    def test_it_mentions_the_two_disciplines(self):
        self.assertIn("予約語だけを使う", self.text)
        self.assertIn("一部だけ改変して使わない", self.text)

    def test_it_points_to_revoke_and_reissue_for_real_secrets(self):
        self.assertIn("失効し、再発行", self.text)


if __name__ == "__main__":
    unittest.main()
