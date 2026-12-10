"""Generate the concept gallery images with Codex's built-in image_gen tool (CTW-0081).

One `codex exec` per entry (read-only, no shell needed); the image lands in
~/.codex/generated_images/<session id>/ and this script copies it to the entry's Path.
Skips entries whose PNG already exists, so it is safe to re-run after failures.

Run: python tools/gen_concepts.py [ART-02 ART-05 ...]   (no args = all missing)
"""
import concurrent.futures as cf
import pathlib
import re
import shutil
import subprocess
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
GALLERY = ROOT / "docs/04_UX_AND_ART/CONCEPT_GALLERY.md"
GEN_DIR = pathlib.Path.home() / ".codex/generated_images"
WORKERS = 4


def parse():
    text = GALLERY.read_text(encoding="utf8")
    style = re.search(r"\*\*Style prefix\*\*.*?\n> (.+)", text).group(1)
    ui_addon = re.search(r"Common UI prompt add-on: \*(.+?)\*", text).group(1)
    sheet = re.search(r"Each sheet: (.+?) Size 1536", text).group(1)
    entries = []
    for block in re.split(r"\n### ", text)[1:]:
        m = re.match(r"(ART-\d+)", block)
        path = re.search(r"\*\*Path:\*\* `([^`]+)`", block)
        prompt = re.search(r"\n> (.+)", block)
        if not (m and path and prompt):
            continue
        size = re.search(r"\*\*Size:\*\* (\d+×\d+)", block)
        n = int(m.group(1)[4:])
        extra = sheet if 2 <= n <= 13 else ui_addon if 23 <= n <= 27 else ""
        entries.append({
            "id": m.group(1),
            "path": ROOT / path.group(1),
            "prompt": f"{style} {extra} {prompt.group(1)}".strip(),
            "size": size.group(1).replace("×", "x") if size else "1536x1024",
        })
    return entries


def generate(e):
    instruction = (
        "Use your built-in image_gen tool exactly once to generate this image, then stop. "
        "Do not run shell commands or edit files. "
        f"Aspect/size: {e['size']} (closest supported). Image prompt: {e['prompt']}"
    )
    out = subprocess.run(
        ["codex.cmd", "exec", "-s", "read-only", "-C", str(ROOT), "--skip-git-repo-check", instruction],
        capture_output=True, text=True, encoding="utf8", errors="replace", timeout=900,
    )
    sid = re.search(r"session id: (\S+)", out.stdout + out.stderr)
    pngs = sorted((GEN_DIR / sid.group(1)).glob("*.png"), key=lambda p: p.stat().st_mtime) if sid else []
    if not pngs:
        return e["id"], f"FAILED (no image; exit {out.returncode})"
    e["path"].parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(pngs[-1], e["path"])
    return e["id"], f"saved {e['path'].relative_to(ROOT)}"


if __name__ == "__main__":
    entries = parse()
    assert len(entries) == 29, f"expected 29 gallery entries, parsed {len(entries)}"
    want = set(sys.argv[1:])
    todo = [e for e in entries if (e["id"] in want) or (not want and not e["path"].exists())]
    print(f"{len(todo)} image(s) to generate, {WORKERS} at a time")
    with cf.ThreadPoolExecutor(WORKERS) as pool:
        for art_id, result in pool.map(generate, todo):
            print(art_id, result, flush=True)
    done = sum(e["path"].exists() for e in entries)
    print(f"\n{done} of 29 images present")
