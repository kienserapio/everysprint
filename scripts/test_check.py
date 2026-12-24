"""Tests for the front matter checks in check.py. Run: python3 scripts/test_check.py"""

import unittest

from build import yaml_string
from check import parse_front_matter


def parse(*lines: str) -> tuple[dict[str, str], list[str]]:
    return parse_front_matter("\n".join(["---", *lines, "---", "", "Body: text", ""]))


class FrontMatter(unittest.TestCase):
    def test_accepts_plain_and_quoted_text(self) -> None:
        for raw, want in [
            ("Reviews one pull request.", "Reviews one pull request."),
            ("Read, Grep, Glob", "Read, Grep, Glob"),
            ("Reads https://example.com pages", "Reads https://example.com pages"),
            ("No changes", "No changes"),
            ("One:\u00a0two\u00a0#three", "One:\u00a0two\u00a0#three"),
            ('"Stage 1: \\"find\\" it # now"', 'Stage 1: "find" it # now'),
            ('"false"', "false"),
            ("Caf\u00e9 \u00a0 \U0001F469\u200d\U0001F4BB", "Caf\u00e9 \u00a0 \U0001F469\u200d\U0001F4BB"),
            ('"Ready: \U0001F44D"', "Ready: \U0001F44D"),
        ]:
            with self.subTest(raw=raw):
                self.assertEqual(parse(f"description: {raw}"), ({"description": want}, []))

    def test_rejects_values_yaml_would_refuse_or_misread(self) -> None:
        for raw in [
            "false", "null", "Yes", "off", "~", "123", "1.5", "2026-12-17", ".inf",
            "Stage 1: find it", "Stage 1:\tfind it", "Ends with:", "Uses # signs", "Uses\t# signs",
            "false\t", "a\tb", "a\x00b", '"a\\u0000b"', '"a\\ud800b"', '"a\\ud83d\\udc4d"', '"a\\nb"',
            "[a, b]", "- item", "@name", "'single'", '"open', '"a" b', '""', "",
        ]:
            with self.subTest(raw=raw):
                self.assertTrue(parse(f"description: {raw}")[1])

    def test_rejects_broken_lines_and_headers(self) -> None:
        for lines in [["name: a", "name: b"], ["name"], ["name:a"], ["name: a", "  nested: b"], ["name: a", "- b"],
                      ["on: a"], ["true: a"], ["k" * 1025 + ": a"]]:
            with self.subTest(lines=lines):
                self.assertTrue(parse(*lines)[1])
        for text in ["No header\n", "---\nname: a\n", "---\nname: a\n---x\n"]:
            with self.subTest(text=text):
                self.assertTrue(parse_front_matter(text)[1])

    def test_returns_decoded_text_for_length_checks(self) -> None:
        text = "é" * 1024
        self.assertEqual(len(parse(f'description: "{text}"')[0]["description"]), 1024)

    def test_generator_output_reads_back_unchanged(self) -> None:
        for text in ['Stage 1: "find" it # now', "C:\\new", "One:\u00a0two", "false"]:
            with self.subTest(text=text):
                self.assertEqual(parse(f"description: {yaml_string(text)}"), ({"description": text}, []))
        for text in ["a\nb", "a\tb", "a\x00b"]:
            with self.subTest(text=text), self.assertRaises(ValueError):
                yaml_string(text)


if __name__ == "__main__":
    unittest.main()
