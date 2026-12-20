#!/usr/bin/env python3
"""Extract text, image metadata and reference thumbnails from lecture decks.

Supports PDF (via PyMuPDF) and PPTX (via python-pptx).
Usage:
    python extract_slides.py --input deck1.pdf deck2.pptx --out extracted.json \
        --render-dir slides/

For PDFs, --render-dir writes one PNG per page (reference only; the final
interactive deck must redraw figures as inline SVG, not embed these images).
For PPTX, embedded images are saved next to the rendered (if any) pages; PPTX
page thumbnails require LibreOffice and are not produced by default.
"""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path


def _ext_for_suffix(p: Path) -> str:
    return p.suffix.lower()


def extract_pdf(path: Path, render_dir: Path | None, dpi: int) -> dict:
    import pymupdf  # PyMuPDF >= 1.24; older installs expose "fitz"

    doc = pymupdf.open(path)
    pages = []
    stem = path.stem
    for i, page in enumerate(doc, start=1):
        entry = {
            "page": i,
            "text": page.get_text("text").strip(),
            "images": [],
        }
        for img in page.get_images(full=True):
            xref = img[0]
            try:
                info = doc.extract_image(xref)
                entry["images"].append({
                    "xref": xref,
                    "width": info.get("width"),
                    "height": info.get("height"),
                    "ext": info.get("ext"),
                    "bytes": len(info.get("image", b"")),
                })
            except Exception as exc:  # pragma: no cover - defensive
                entry["images"].append({"xref": xref, "error": str(exc)})
        if render_dir is not None:
            render_dir.mkdir(parents=True, exist_ok=True)
            out_png = render_dir / f"{stem}_p{i:03d}.png"
            pix = page.get_pixmap(dpi=dpi)
            pix.save(out_png)
            entry["thumbnail"] = str(out_png)
        pages.append(entry)
    doc.close()
    return {
        "file": str(path),
        "type": "pdf",
        "page_count": len(pages),
        "pages": pages,
    }


def extract_pptx(path: Path, render_dir: Path | None) -> dict:
    try:
        from pptx import Presentation
        from pptx.enum.shapes import MSO_SHAPE_TYPE
    except Exception as exc:  # pragma: no cover
        raise RuntimeError(
            "python-pptx is required for PPTX input: pip install python-pptx"
        ) from exc

    prs = Presentation(path)
    pages = []
    stem = path.stem
    for i, slide in enumerate(prs.slides, start=1):
        texts = []
        images = []
        for shape in slide.shapes:
            if shape.has_text_frame and shape.text_frame.text.strip():
                texts.append(shape.text_frame.text.strip())
            if getattr(shape, "shape_type", None) == MSO_SHAPE_TYPE.PICTURE:
                try:
                    img = shape.image
                    img_ext = (img.ext or "bin").lower()
                    data = img.blob
                    meta = {
                        "name": shape.name,
                        "ext": img_ext,
                        "bytes": len(data),
                    }
                    if render_dir is not None:
                        render_dir.mkdir(parents=True, exist_ok=True)
                        out_img = render_dir / f"{stem}_p{i:03d}_img{len(images) + 1:02d}.{img_ext}"
                        out_img.write_bytes(data)
                        meta["saved_to"] = str(out_img)
                    images.append(meta)
                except Exception as exc:  # pragma: no cover
                    images.append({"name": shape.name, "error": str(exc)})
        notes = ""
        try:
            if slide.has_notes_slide:
                notes = slide.notes_slide.notes_text_frame.text.strip()
        except Exception:
            pass
        pages.append({
            "page": i,
            "text": "\n".join(texts),
            "notes": notes,
            "images": images,
        })
    return {
        "file": str(path),
        "type": "pptx",
        "page_count": len(pages),
        "pages": pages,
    }


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--input", "-i", nargs="+", required=True, help="PDF/PPTX files")
    ap.add_argument("--out", "-o", default="extracted.json", help="output JSON")
    ap.add_argument("--render-dir", default=None, help="directory for reference thumbnails/images")
    ap.add_argument("--dpi", type=int, default=110, help="PDF thumbnail DPI (default 110)")
    args = ap.parse_args(argv)

    render_dir = Path(args.render_dir) if args.render_dir else None
    decks = []
    for raw in args.input:
        path = Path(raw)
        if not path.exists():
            print(f"ERROR: not found: {path}", file=sys.stderr)
            return 2
        suffix = _ext_for_suffix(path)
        try:
            if suffix == ".pdf":
                deck = extract_pdf(path, render_dir, args.dpi)
            elif suffix in {".pptx", ".pptm"}:
                deck = extract_pptx(path, render_dir)
            else:
                print(f"ERROR: unsupported type {suffix}: {path}", file=sys.stderr)
                return 2
        except Exception as exc:
            print(f"ERROR extracting {path}: {exc}", file=sys.stderr)
            return 1
        decks.append(deck)
        print(f"OK {path.name}: {deck['page_count']} pages")

    out_path = Path(args.out)
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(json.dumps(decks, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Wrote {out_path}")
    total = sum(d["page_count"] for d in decks)
    print(f"Total pages across {len(decks)} deck(s): {total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
