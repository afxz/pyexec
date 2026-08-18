#!/usr/bin/env python3
"""Command-line wrapper that executes the _upjar.sh shell script.

The shell script is expected to live in the same directory as this tool.
Any extra command-line arguments are passed through to _upjar.sh unchanged.

Examples:
    python run_spyexec.py
    python run_spyexec.py --cwd /some/path extra-arg1 extra-arg2
"""

from __future__ import annotations

import argparse
import os
import shlex
import shutil
import subprocess
import sys

# When frozen into a PyInstaller one-file bundle, bundled data files are
# extracted to a temp dir (sys._MEIPASS) and __file__ points there.
FROZEN = getattr(sys, "frozen", False)
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
APP_DIR = os.path.dirname(os.path.abspath(sys.executable)) if FROZEN else SCRIPT_DIR


def resolve_upjar() -> str:
    """Locate _upjar.sh: bundled copy, or external file next to the exe."""
    if not FROZEN:
        return os.path.join(SCRIPT_DIR, "_upjar.sh")
    # Prefer an _upjar.sh sitting next to the executable so it can be updated
    # without rebuilding; fall back to the copy bundled into the exe.
    external = os.path.join(APP_DIR, "_upjar.sh")
    if os.path.isfile(external):
        return external
    return os.path.join(getattr(sys, "_MEIPASS", ""), "_upjar.sh")


UPJAR_SH = resolve_upjar()


def find_shell() -> str | None:
    """Return a POSIX shell (bash preferred) available on PATH."""
    for candidate in ("bash", "sh"):
        path = shutil.which(candidate)
        if path:
            return path
    return None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog=os.path.basename(sys.executable) if FROZEN else os.path.basename(__file__),
        description="Execute the _upjar.sh shell script located in the same "
                    "directory as this tool.",
        epilog="All extra arguments are passed through to _upjar.sh.",
    )
    parser.add_argument(
        "--cwd",
        default=APP_DIR,
        help="working directory for _upjar.sh (default: the executable's directory)",
    )
    parser.add_argument(
        "extra",
        nargs=argparse.REMAINDER,
        help="arguments passed through to _upjar.sh",
    )
    args = parser.parse_args(argv)

    if not os.path.isfile(UPJAR_SH):
        print(f"error: {UPJAR_SH!r} not found", file=sys.stderr)
        return 1

    shell = find_shell()
    if shell is None:
        print("error: no bash/sh found on PATH to run _upjar.sh", file=sys.stderr)
        return 1

    # Windows shells (Git Bash, etc.) accept forward-slash paths more reliably.
    script = UPJAR_SH.replace("\\", "/") if os.name == "nt" else UPJAR_SH
    command = [shell, script, *args.extra]

    print(f"+ {shlex.join(command)}")
    try:
        proc = subprocess.run(command, cwd=args.cwd)
    except OSError as exc:
        print(f"error: failed to run {shell!r}: {exc}", file=sys.stderr)
        return 1
    return proc.returncode


if __name__ == "__main__":
    sys.exit(main())
