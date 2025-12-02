from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from pathlib import Path

MAIN_PY = """\
def main():
    print("hello")

if __name__ == "__main__":
    main()
"""


def run_uv(args: list[str], cwd: Path | None = None, verbose: bool = False) -> None:
    cmd = ["uv", "-qq", *args]  # -qq => silent stdout :contentReference[oaicite:1]{index=1}

    if verbose:
        subprocess.check_call(cmd, cwd=str(cwd) if cwd else None)
        return

    # Capture *both* stdout and stderr to keep the CLI clean, but still surface errors.
    res = subprocess.run(
        cmd,
        cwd=str(cwd) if cwd else None,
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
    )
    if res.returncode != 0:
        if res.stdout:
            sys.stderr.write(res.stdout)
        if res.stderr:
            sys.stderr.write(res.stderr)
        raise SystemExit(res.returncode)


def main() -> int:
    p = argparse.ArgumentParser(prog="uvmk")
    p.add_argument("name", help="Project directory name")
    p.add_argument("--verbose", action="store_true", help="Show uv output")
    args = p.parse_args()

    if shutil.which("uv") is None:
        raise SystemExit("Error: `uv` not found on PATH. Install uv first.")

    name = args.name.strip()
    if not name:
        raise SystemExit("Error: project name cannot be empty.")

    run_uv(["init", name], verbose=args.verbose)
    project = (Path.cwd() / name).resolve()

    run_uv(["venv"], cwd=project, verbose=args.verbose)

    main_py = project / "main.py"
    if not main_py.exists():
        main_py.write_text(MAIN_PY, encoding="utf-8")

    print(f"✅ Created {project}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
