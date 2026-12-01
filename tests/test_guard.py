"""The tutor's keys guard (tutor/.claude/hooks/keys_guard.py).

Each test runs the guard the way Claude Code does: as a subprocess with the PreToolUse hook input as
JSON on stdin and CLAUDE_PROJECT_DIR set to a scratch workspace. Exit 0 lets the tool call run, and
exit 2 blocks it and prints one line on stderr.
"""

from __future__ import annotations

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

GUARD = Path(__file__).resolve().parent.parent / "tutor" / ".claude" / "hooks" / "keys_guard.py"


class GuardTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        cls.root = os.path.realpath(cls.tmp.name)
        for folder in ("keys", "lessons", "quizzes"):
            os.makedirs(os.path.join(cls.root, folder))
        for name in ("keys/0001.json", "lessons/0001-a.html", "quizzes/0001.json", "MISSION.md"):
            Path(cls.root, name).write_text("x")

    @classmethod
    def tearDownClass(cls):
        cls.tmp.cleanup()

    def run_guard(self, tool, tool_input, agent=None, raw=None):
        data = {"tool_name": tool, "tool_input": tool_input, "cwd": self.root}
        if agent:
            data["agent_type"] = agent
        env = dict(os.environ, CLAUDE_PROJECT_DIR=self.root)
        return subprocess.run(
            [sys.executable, str(GUARD)],
            input=raw if raw is not None else json.dumps(data),
            capture_output=True,
            text=True,
            env=env,
        )

    def assertBlocked(self, result):
        self.assertEqual(result.returncode, 2, result.stderr)
        self.assertIn("keys/", result.stderr)

    def assertAllowed(self, result):
        self.assertEqual(result.returncode, 0, result.stderr)

    def test_main_read_of_a_key_is_blocked(self):
        for path in (
            "keys/0001.json",
            "./keys/0001.json",
            "keys/../keys/0001.json",
            os.path.join(self.root, "keys", "0001.json"),
            "keys\\0001.json",
        ):
            with self.subTest(path=path):
                self.assertBlocked(self.run_guard("Read", {"file_path": path}))

    def test_main_grep_into_keys_is_blocked(self):
        for tool_input in (
            {"pattern": "answer", "path": "keys"},
            {"pattern": "answer", "path": "keys/0001.json"},
            {"pattern": "answer"},
            {"pattern": "answer", "path": "."},
            {"pattern": "answer", "path": "lessons", "glob": "keys/*.json"},
        ):
            with self.subTest(tool_input=tool_input):
                self.assertBlocked(self.run_guard("Grep", tool_input))

    def test_main_glob_of_keys_is_blocked(self):
        for tool_input in ({"pattern": "keys/*.json"}, {"pattern": "*.json", "path": "keys"}):
            with self.subTest(tool_input=tool_input):
                self.assertBlocked(self.run_guard("Glob", tool_input))

    def test_main_bash_reaching_keys_is_blocked(self):
        for command in (
            "cat keys/0001.json",
            "cat ./keys/0001.json",
            "head -n 5 keys\\0001.json",
            "cd keys && cat 0001.json",
            "cat k*s/0001.json",
            "cat ke?s/0001.json",
            "cat */0001.json",
            "a=ke; cat ${a}ys/0001.json",
            "cat $(echo keys)/0001.json",
            "grep -rn answer .",
            "rg answer",
            "find . -name '*.json'",
            "ls -R",
        ):
            with self.subTest(command=command):
                self.assertBlocked(self.run_guard("Bash", {"command": command}))

    def test_main_powershell_reaching_keys_is_blocked(self):
        for command in ("Get-Content keys\\0001.json", "gc ./keys/0001.json", "Get-ChildItem -Recurse keys"):
            with self.subTest(command=command):
                self.assertBlocked(self.run_guard("PowerShell", {"command": command}))

    def test_the_grader_may_read_keys(self):
        self.assertAllowed(self.run_guard("Read", {"file_path": "keys/0001.json"}, agent="grader"))
        self.assertAllowed(self.run_guard("Grep", {"pattern": "answer", "path": "keys"}, agent="grader"))
        self.assertAllowed(self.run_guard("Bash", {"command": "cat keys/0001.json"}, agent="grader"))

    def test_the_grade_reviewer_may_read_keys(self):
        self.assertAllowed(self.run_guard("Read", {"file_path": "keys/0001.json"}, agent="grade-reviewer"))

    def test_other_subagents_may_not_read_keys(self):
        for agent in ("quiz-reviewer", "lesson-reviewer", "planner", "graders", "Grader"):
            with self.subTest(agent=agent):
                self.assertBlocked(self.run_guard("Read", {"file_path": "keys/0001.json"}, agent=agent))

    def test_other_reads_by_the_main_conversation_still_work(self):
        cases = (
            ("Read", {"file_path": "quizzes/0001.json"}),
            ("Read", {"file_path": "MISSION.md"}),
            ("Read", {"file_path": "lessons/0001-a.html"}),
            ("Grep", {"pattern": "x", "path": "lessons"}),
            ("Glob", {"pattern": "**/*.html"}),
            ("Glob", {"pattern": "lessons/*.html"}),
            ("Bash", {"command": "ls lessons"}),
            ("Bash", {"command": "cat quizzes/0001.json"}),
            ("Bash", {"command": "grep -rn x lessons"}),
            ("PowerShell", {"command": "Get-Content MISSION.md"}),
            ("Write", {"file_path": "keys/0002.json", "content": "{}"}),
        )
        for tool, tool_input in cases:
            with self.subTest(tool=tool, tool_input=tool_input):
                self.assertAllowed(self.run_guard(tool, tool_input))

    def test_unreadable_input_is_blocked(self):
        for raw in ("", "not json", "[]", '{"tool_name": "Read", "tool_input": "keys/0001.json"}'):
            with self.subTest(raw=raw):
                self.assertEqual(self.run_guard("Read", {}, raw=raw).returncode, 2)


if __name__ == "__main__":
    unittest.main()
