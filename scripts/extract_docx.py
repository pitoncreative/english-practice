"""Extract plain text from .docx files without external libraries."""
import sys
import zipfile
import re
from xml.etree import ElementTree as ET
from pathlib import Path

NS = {"w": "http://schemas.openxmlformats.org/wordprocessingml/2006/main"}


def docx_to_text(path: Path) -> str:
    with zipfile.ZipFile(path) as z:
        with z.open("word/document.xml") as f:
            tree = ET.parse(f)
    root = tree.getroot()
    lines = []
    for para in root.iter(f"{{{NS['w']}}}p"):
        runs = []
        for t in para.iter(f"{{{NS['w']}}}t"):
            if t.text:
                runs.append(t.text)
        # tab characters
        text = "".join(runs).strip()
        if text:
            lines.append(text)
    return "\n".join(lines)


if __name__ == "__main__":
    src = Path(sys.argv[1])
    out = Path(sys.argv[2]) if len(sys.argv) > 2 else None
    text = docx_to_text(src)
    if out:
        out.write_text(text, encoding="utf-8")
        print(f"Wrote {out} ({len(text)} chars)")
    else:
        print(text)
