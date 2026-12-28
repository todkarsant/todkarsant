import os
import sys
import unittest

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".github", "scripts")))
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import scout_issues


class TestScoutIssues(unittest.TestCase):

    def test_sanitize_markdown_table_cell(self):
        text = "Fix bug | issue with | pipe and \n newline \r\n characters"
        cleaned = scout_issues.sanitize_markdown_table_cell(text)
        self.assertEqual(cleaned, "Fix bug \\| issue with \\| pipe and   newline   characters")

    def test_compute_confidence(self):
        # Bug label exact match
        issue_bug_label = {"labels": ["bug"], "comments": 0, "title": "Something broke"}
        self.assertEqual(scout_issues.compute_confidence(issue_bug_label, "normal"), "HIGH")

        # Bug label prefix/substring match like type: bug
        issue_type_bug = {"labels": ["type: bug"], "comments": 0, "title": "Something broke"}
        self.assertEqual(scout_issues.compute_confidence(issue_type_bug, "normal"), "HIGH")

        # Bug in title
        issue_bug_title = {"labels": [], "comments": 0, "title": "[Bug]: Critic retries are counted"}
        self.assertEqual(scout_issues.compute_confidence(issue_bug_title, "normal"), "HIGH")

        # Non-bug, 0 comments, normal repo -> MEDIUM
        issue_feature = {"labels": ["enhancement"], "comments": 0, "title": "Add feature"}
        self.assertEqual(scout_issues.compute_confidence(issue_feature, "normal"), "MEDIUM")

        # Non-bug, 0 comments, slow repo -> HIGH
        self.assertEqual(scout_issues.compute_confidence(issue_feature, "slow"), "HIGH")

        # Any issue in hot repo -> LOW
        self.assertEqual(scout_issues.compute_confidence(issue_bug_label, "hot"), "LOW")

        # Issue with comments -> LOW
        issue_with_comments = {"labels": ["bug"], "comments": 2, "title": "Fix something"}
        self.assertEqual(scout_issues.compute_confidence(issue_with_comments, "normal"), "LOW")

    def test_build_issue_body_sanitizes_titles(self):
        targets = [
            {
                "owner": "test",
                "repo": "repo",
                "number": 101,
                "title": "Title with | pipe | and \n newline",
                "url": "https://github.com/test/repo/issues/101",
                "labels": ["bug"],
                "comments": 0,
                "created_at": "2026-12-27T10:00:00Z",
                "user": "alice",
                "confidence": "HIGH",
                "competition": "NORMAL",
            }
        ]
        body = scout_issues.build_issue_body(targets, "2026-12-27 23:26")
        self.assertIn("Title with \\| pipe \\| and   newline", body)
        self.assertIn("| ✅ HIGH | `test/repo` | [#101](https://github.com/test/repo/issues/101) | Title with \\| pipe \\| and   newline | NORMAL | 0 |", body)

    def test_is_python_relevant(self):
        self.assertTrue(scout_issues.is_python_relevant(["python", "bug"]))
        self.assertFalse(scout_issues.is_python_relevant(["typescript", "bug"]))

    def test_has_self_fix_intent(self):
        self.assertTrue(scout_issues.has_self_fix_intent("I already have a fix for this"))
        self.assertFalse(scout_issues.has_self_fix_intent("This is a bug in the library"))


if __name__ == "__main__":
    unittest.main()