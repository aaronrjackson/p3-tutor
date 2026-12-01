"""Keeps the answer keys in keys/ away from the main conversation.

Claude Code sends the hook input as JSON on stdin. A call made inside a subagent also carries
agent_type, the subagent's name. Exit 0 lets the call run. Exit 2 blocks it, and the model reads
the line printed on stderr.

Rules:
- A subagent named in ALLOWED (the grader, and the grade-reviewer that checks its grades) may do anything.
- Read: blocked when the file is inside keys/.
- Grep: blocked when the search scope is inside keys/, or holds keys/ (the workspace root or a
  folder above it, which includes a search with no path).
- Glob: blocked when the path or a literal part of the pattern names keys/.
- Bash and PowerShell: blocked when a path part of the command can match keys/ (a literal name
  or a wildcard such as k*s), when it expands variables or runs a substitution, and when a
  recursive search has no folder of its own to look in.
- Input the script cannot read is blocked.

Known gaps: a shell command that builds the name some other way, such as an inline interpreter,
and a symbolic link into keys/.
"""

from __future__ import annotations

import fnmatch
import json
import os
import re
import shlex
import sys

ALLOWED = {"grader", "grade-reviewer"}
KEYS = "keys"
RECURSIVE_TOOLS = {"rg", "ag", "ack", "find", "tree", "fd"}
SHELL_SPLIT = re.compile(r"[\s/\\\"'=:;|&<>(),]+")
MESSAGE = (
    "Blocked: the answer keys in keys/ are closed to this conversation. "
    "Grading is done by the grader subagent. Search a folder of your own, such as lessons/, instead."
)


def block(reason: str = "") -> None:
    print(MESSAGE if not reason else f"{MESSAGE} ({reason})", file=sys.stderr)
    sys.exit(2)


def resolve(path: str, cwd: str) -> str:
    path = os.path.expanduser(path.replace("\\", "/"))
    if not os.path.isabs(path):
        path = os.path.join(cwd, path)
    return os.path.realpath(os.path.normpath(path))


def inside(path: str, folder: str) -> bool:
    try:
        return os.path.commonpath([path, folder]) == folder
    except ValueError:
        return False


def names_keys(segment: str, wildcards: bool) -> bool:
    segment = segment.lower()
    if segment == KEYS:
        return True
    if wildcards and any(c in segment for c in "*?[") and segment not in {"**"}:
        return fnmatch.fnmatchcase(KEYS, segment)
    return False


def check_read(tool_input: dict, cwd: str, root: str) -> None:
    path = tool_input.get("file_path") or tool_input.get("path") or ""
    if path and inside(resolve(path, cwd), os.path.join(root, KEYS)):
        block()


def check_grep(tool_input: dict, cwd: str, root: str) -> None:
    keys_dir = os.path.join(root, KEYS)
    scope = resolve(tool_input.get("path") or cwd, cwd)
    if inside(scope, keys_dir) or inside(keys_dir, scope):
        block()
    for part in re.split(r"[/\\]", tool_input.get("glob") or ""):
        if names_keys(part, wildcards=False):
            block()


def check_glob(tool_input: dict, cwd: str, root: str) -> None:
    keys_dir = os.path.join(root, KEYS)
    path = tool_input.get("path")
    if path and inside(resolve(path, cwd), keys_dir):
        block()
    for part in re.split(r"[/\\]", tool_input.get("pattern") or ""):
        if part not in {"*", "**"} and names_keys(part, wildcards=False):
            block()


def has_own_folder(args: list[str], cwd: str, root: str) -> bool:
    keys_dir = os.path.join(root, KEYS)
    for arg in args:
        if arg.startswith("-"):
            continue
        path = resolve(arg, cwd)
        if os.path.isdir(path) and path != root and inside(path, root) and not inside(path, keys_dir):
            return True
    return False


def check_shell(tool_input: dict, cwd: str, root: str) -> None:
    command = tool_input.get("command") or ""
    if "$" in command or "`" in command:
        block("no variables or substitutions")
    for segment in SHELL_SPLIT.split(command):
        if names_keys(segment, wildcards=True):
            block()
    try:
        words = shlex.split(command, posix=True)
    except ValueError:
        block("a command it cannot read")
    for index, word in enumerate(words):
        name = word.replace("\\", "/").rsplit("/", 1)[-1].lower()
        rest = []
        for follower in words[index + 1:]:
            if follower in {"|", "||", "&&", ";", "|&"}:
                break
            rest.append(follower)
        recursive = name in RECURSIVE_TOOLS
        if name in {"grep", "egrep", "fgrep"}:
            recursive = any(a in {"--recursive", "-R"} or (re.fullmatch(r"-[A-Za-z]*[rR][A-Za-z]*", a) is not None) for a in rest)
        if name == "ls":
            recursive = any(a == "--recursive" or re.fullmatch(r"-[A-Za-z]*R[A-Za-z]*", a) for a in rest)
        if recursive and not has_own_folder(rest, cwd, root):
            block("a recursive search needs a folder of its own")


CHECKS = {
    "Read": check_read,
    "Grep": check_grep,
    "Glob": check_glob,
    "Bash": check_shell,
    "PowerShell": check_shell,
}


def main() -> None:
    try:
        data = json.load(sys.stdin)
        tool_input = data.get("tool_input") or {}
        cwd = data.get("cwd") or os.getcwd()
        root = os.path.realpath(os.environ.get("CLAUDE_PROJECT_DIR") or cwd)
        agent = data.get("agent_type")
        tool = data.get("tool_name")
        if not isinstance(tool_input, dict):
            raise ValueError("tool_input is not an object")
    except Exception:
        block("unreadable input")
    if agent in ALLOWED:
        sys.exit(0)
    check = CHECKS.get(tool)
    if check:
        check(tool_input, cwd, root)
    sys.exit(0)


if __name__ == "__main__":
    main()
