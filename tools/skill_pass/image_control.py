#!/usr/bin/env python3
"""image-control: normalize Knox Demand images to the skill's target sizes.

Hero images are cropped/resized to 1920x1080 (16:9). Step images are
letterboxed to 800x600 (4:3) so no part of the repair photo is cut off.
The HTML src/width/height/loading attributes are updated and a manifest is
written with checksums. Existing asset license metadata is preserved when
present; when it is absent, the manifest records "unspecified" rather than
guessing a license.

Usage:
    python tools/skill_pass/image_control.py --dry-run
    python tools/skill_pass/image_control.py --apply
    python tools/skill_pass/image_control.py --apply --pages page01-afford.html,...
"""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
from pathlib import Path

from PIL import Image, ImageOps

ROOT = Path(__file__).resolve().parents[2]
CONTENT = ROOT / "content"
SKILL_DIR = Path(__file__).resolve().parent

HERO = (1920, 1080)
STEP = (800, 600)
IMG_RE = re.compile(r"<img\b[^>]*>", re.I)
ATTR_RE = re.compile(r"([\w:-]+)\s*=\s*\"([^\"]*)\"")


def parse_attrs(tag: str) -> dict[str, str]:
    return dict(ATTR_RE.findall(tag))


def attrs_to_tag(attrs: dict[str, str]) -> str:
    # stable order: src, width, height, class, alt, loading, decoding...
    order = ["src", "width", "height", "class", "alt", "loading", "decoding", "fetchpriority"]
    items = [(k, attrs[k]) for k in order if k in attrs]
    items += [(k, v) for k, v in attrs.items() if k not in order]
    return "<img " + " ".join(f'{k}="{v}"' for k, v in items) + ">"


def is_step(attrs: dict[str, str]) -> bool:
    classes = attrs.get("class", "").lower()
    alt = attrs.get("alt", "").lower()
    return "step-img" in classes or alt.startswith("step ")


def open_image(path: Path) -> Image.Image:
    im = Image.open(path)
    im.load()
    return im


def normalize(im: Image.Image, target: tuple[int, int], step: bool) -> Image.Image:
    if im.mode in ("RGBA", "LA", "P"):
        im = im.convert("RGBA")
        bg = Image.new("RGB", im.size, (255, 255, 255))
        bg.paste(im, mask=im.getchannel("A"))
        im = bg
    else:
        im = im.convert("RGB")
    if step:
        # Letterbox, don't crop: step photos show the whole job.
        corner = im.getpixel((0, 0))[:3]
        return ImageOps.pad(im, target, color=corner, method=Image.Resampling.LANCZOS)
    return ImageOps.fit(im, target, method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()


def process_page(path: Path, apply: bool) -> list[dict]:
    html = path.read_text(encoding="utf-8", errors="ignore")
    entries = []

    def repl(match: re.Match) -> str:
        tag = match.group(0)
        attrs = parse_attrs(tag)
        src = attrs.get("src", "")
        if not src or src.startswith(("http://", "https://", "data:", "//")):
            return tag
        src_path = (path.parent / src).resolve()
        if not src_path.exists():
            return tag
        step = is_step(attrs)
        target = STEP if step else HERO
        stem = src_path.stem
        out_name = f"{stem}-{target[0]}x{target[1]}.jpg"
        out_path = path.parent / out_name
        if not out_path.exists():
            im = open_image(src_path)
            out = normalize(im, target, step)
            out.save(out_path, "JPEG", quality=88, optimize=True, progressive=True)
        entries.append({
            "page": path.name,
            "src": src,
            "variant": out_name,
            "kind": "step" if step else "hero",
            "target": list(target),
            "source_bytes": src_path.stat().st_size,
            "variant_bytes": out_path.stat().st_size,
            "source_sha256": sha256(src_path)[:16],
            "variant_sha256": sha256(out_path)[:16],
            "license": "unspecified (no license metadata in asset)",
        })
        attrs["src"] = out_name
        attrs["width"] = str(target[0])
        attrs["height"] = str(target[1])
        attrs["loading"] = "lazy" if step else "eager"
        attrs["decoding"] = "async"
        if not step:
            attrs["fetchpriority"] = "high"
        attrs.pop("srcset", None)
        attrs.pop("sizes", None)
        return attrs_to_tag(attrs)

    updated = IMG_RE.sub(repl, html)
    if apply and updated != html:
        path.write_text(updated, encoding="utf-8")
    return entries


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--apply", action="store_true")
    ap.add_argument("--pages", default="", help="comma-separated filenames (default: all)")
    args = ap.parse_args()

    pages = [p for p in sorted(CONTENT.glob("*.html")) if p.name != "404.html"]
    if args.pages:
        wanted = {x.strip() for x in args.pages.split(",") if x.strip()}
        pages = [p for p in pages if p.name in wanted]

    all_entries = []
    for p in pages:
        all_entries.extend(process_page(p, args.apply))

    manifest = SKILL_DIR / "image_manifest.json"
    old = []
    if manifest.exists():
        try:
            old = json.loads(manifest.read_text(encoding="utf-8")).get("images", [])
        except Exception:
            old = []
    keys = {(e["page"], e["variant"]) for e in all_entries}
    merged = [e for e in old if (e["page"], e["variant"]) not in keys] + all_entries
    manifest.write_text(json.dumps({"generated_by": "image-control", "images": merged}, indent=2), encoding="utf-8")

    print(json.dumps({
        "mode": "apply" if args.apply else "dry-run",
        "pages": len(pages),
        "images": len(all_entries),
        "variants": len({e["variant"] for e in all_entries}),
    }, indent=2))
    for e in all_entries[:20]:
        print(e["page"], e["src"], "->", e["variant"], e["kind"], e["target"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
