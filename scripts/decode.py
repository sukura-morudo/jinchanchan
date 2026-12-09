#!/usr/bin/env python3
"""Assemble _site/ for GitHub Pages.

- Copy everything under src/ into _site/ (text files, pushed as-is).
- For every file under b64/ named <path>.b64, base64-decode it and write
  the result to _site/<path> (suffix stripped). Binaries are stored as
  base64 text in the repo because the push path only accepts UTF-8 text.
- Write _site/CNAME (tahiniai.cc) and _site/.nojekyll.
"""
import base64
import pathlib
import shutil
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SITE = ROOT / "_site"


def main() -> int:
    if SITE.exists():
        shutil.rmtree(SITE)
    SITE.mkdir(parents=True)

    src = ROOT / "src"
    for p in sorted(src.rglob("*")):
        if p.is_file():
            dest = SITE / p.relative_to(src)
            dest.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(p, dest)

    b64root = ROOT / "b64"
    n = 0
    for p in sorted(b64root.rglob("*.b64")):
        rel = p.relative_to(b64root)
        dest = SITE / pathlib.Path(str(rel)[: -len(".b64")])
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(base64.b64decode(p.read_text(encoding="ascii").strip()))
        n += 1

    (SITE / "CNAME").write_text("tahiniai.cc\n", encoding="ascii")
    (SITE / ".nojekyll").write_text("", encoding="ascii")
    print(f"assembled _site: decoded {n} binary files")
    return 0


if __name__ == "__main__":
    sys.exit(main())
