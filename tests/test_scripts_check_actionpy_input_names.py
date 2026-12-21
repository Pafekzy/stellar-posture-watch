#!/usr/bin/env python3
"""Focused boundary tests for input_names in scripts/check_action.py (issue #197).

These direct text-only calls pin where the top-level ``inputs:`` block ends and how
representative input descriptions are collected. They use no fixtures, files or network
access. Production code, renderer escaping and the hidden state comment are unchanged by
this module.
"""

from __future__ import annotations

import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "scripts"))

import check_action  # noqa: E402


class TestInputNames(unittest.TestCase):
    def test_a_same_level_line_ends_the_inputs_block(self) -> None:
        lines = [
            "name: Example",
            "inputs:",
            "  config:",
            "    description: Configuration path",
            "    required: true",
            "runs:",
            "  using: composite",
        ]

        self.assertEqual(
            check_action.input_names(lines),
            {"config": ["description: Configuration path", "required: true"]},
        )

    def test_multiple_input_names_collect_representative_descriptions(self) -> None:
        lines = [
            "inputs:",
            "  config:",
            "    description: Configuration path",
            "    default: example.toml",
            "  github-token:",
            "    description: API token",
            "    required: true",
            "runs:",
            "  using: composite",
        ]

        self.assertEqual(
            check_action.input_names(lines),
            {
                "config": ["description: Configuration path", "default: example.toml"],
                "github-token": ["description: API token", "required: true"],
            },
        )


if __name__ == "__main__":
    unittest.main()
