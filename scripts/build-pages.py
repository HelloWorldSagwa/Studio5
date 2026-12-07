"""Build the public Studio5 site in dist/ for Cloudflare Pages direct uploads."""
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "dist"
FILE_TYPES = {".html", ".css", ".js", ".jpg", ".png"}

def is_public(path):
    if path.parts[0] in {"Docs", "scripts", ".github"}:
        return False
    return path.suffix in FILE_TYPES or (path.parts[0] == "hypecheese" and path.suffix == ".json")

def main():
    tracked = subprocess.check_output(["git", "ls-files", "-z"], cwd=ROOT)
    paths = [Path(name) for name in tracked.decode().split("\0") if name]
    if OUTPUT.is_dir():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir()
    for path in filter(is_public, paths):
        src, dest = ROOT / path, OUTPUT / path
        if src.is_symlink():
            raise ValueError(f"Unexpected symbolic link: {path}")
        dest.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(src, dest)
    (OUTPUT / "404.html").write_text('<!doctype html><html lang="ko"><meta charset="utf-8"><title>404</title><p>페이지를 찾을 수 없습니다.</p></html>', encoding="utf-8")

if __name__ == "__main__":
    main()
