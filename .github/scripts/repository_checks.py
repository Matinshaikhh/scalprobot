"""Offline repository hygiene checks; not an MQL5 compiler or runtime test."""
import ast
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PATTERNS = {
    "private key": rb"-----BEGIN (?:RSA |EC |OPENSSH |DSA )?PRIVATE KEY-----",
    "AWS access key": rb"\b(?:AKIA|ASIA)[A-Z0-9]{16}\b",
    "GitHub token": rb"\b(?:gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{40,})\b",
    "OpenAI-style key": rb"\bsk-(?:proj-)?[A-Za-z0-9_-]{32,}\b",
}
REQUIRED = ("README.md", "LICENSE", "THIRD_PARTY.md", "CONTRIBUTING.md",
            "SECURITY.md", "MQL5/Experts/ScalpRobotPro/ScalpRobotPro.mq5",
            "MQL5/Scripts/ScalpRobotPro/P6ProductionCheck.mq5")

def main():
    names = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT).split(b"\0")
    paths = [ROOT / name.decode("utf-8") for name in names if name]
    errors = []
    for name in REQUIRED:
        if not (ROOT / name).is_file():
            errors.append(f"Missing required file: {name}")
    for path in paths:
        if path.is_symlink() or not path.is_file():
            continue
        relative = path.relative_to(ROOT)
        data = path.read_bytes()
        if path.suffix == ".py":
            try:
                ast.parse(data, filename=str(relative))
            except (SyntaxError, ValueError):
                errors.append(f"Python syntax error: {relative}")
        # Scan raw and UTF-16 source bytes; never print matched secrets.
        if data.startswith((b"\xff\xfe", b"\xfe\xff")):
            data = data.decode("utf-16", errors="replace").encode("utf-8")
        for kind, pattern in PATTERNS.items():
            if re.search(pattern, data):
                errors.append(f"Potential {kind}: {relative}")
    for error in errors:
        print(error)
    print(f"Checked {len(paths)} tracked paths; {len(errors)} finding(s).")
    return int(bool(errors))

if __name__ == "__main__":
    raise SystemExit(main())
