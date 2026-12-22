"""Builds STYX Blackwall into fonts/.

variable/  TTF with drip axes
static/    TTF and OTF
web/       WOFF2 of variable font, full + scripts, + CSS

    pip install -r requirements.txt
    python scripts/build.py
"""

import shutil
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

from fontTools.subset import Options, Subsetter, parse_unicodes
from fontTools.ttLib import TTFont, newTable
from fontTools.ttLib.tables import ttProgram

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "fonts"
FILE, FAMILY = "STYXBlackwall", "STYX Blackwall"
# One file for latin for kerning
SUBSETS = {
    "greek": "U+0370-03FF",
    "cyrillic": "U+0400-052F",
    "japanese": "U+3000-30FF,U+FF00-FFEF",
    "korean": "U+3130-318F,U+AC00-D7AF",
    "latin": "U+0000-036F,U+1E00-1EFF,U+2000-2BFF,U+FEFF,U+FFFD",
}


def fontmake(source, kind, path):
    flag = "-m" if source.endswith(".designspace") else "-u"
    path.parent.mkdir(parents=True, exist_ok=True)
    run = subprocess.run([sys.executable, "-m", "fontmake", flag, f"sources/{source}", "-o", kind, "--output-path", str(path)],
                         capture_output=True, text=True, cwd=ROOT)
    if run.returncode:
        sys.exit(run.stderr)
    if path.suffix == ".ttf":
        dropout(path)


def dropout(path):
    """Smart dropout control and gasp for a font without hints (as gftools fix-nonhinting)."""
    font = TTFont(path)
    prep = newTable("prep")
    prep.program = ttProgram.Program()
    prep.program.fromAssembly(["PUSHW[ ]", "511", "SCANCTRL[ ]", "PUSHB[ ]", "4", "SCANTYPE[ ]"])
    font["prep"] = prep
    gasp = newTable("gasp")
    gasp.version, gasp.gaspRange = 1, {0xFFFF: 0x000F}
    font["gasp"] = gasp
    font.save(path)


def web(src, dest, unicodes):
    font = TTFont(src)
    s = Subsetter(Options(layout_features=["*"], name_IDs=["*"], name_languages=["*"], notdef_outline=True))
    s.populate(unicodes=unicodes)
    s.subset(font)
    font.flavor = "woff2"
    font.save(dest)


def css():
    return "".join(f"""/* {name} */
@font-face {{
  font-family: "{FAMILY}";
  font-display: swap;
  src: url("{FILE}-{name}.woff2") format("woff2");
  unicode-range: {ranges.replace(",", ", ")};
}}
""" for name, ranges in SUBSETS.items())


def main():
    shutil.rmtree(OUT, ignore_errors=True)
    variable = OUT / "variable" / f"{FILE}-Variable.ttf"
    ufo = f"{FILE}-Regular.ufo"
    with ThreadPoolExecutor() as pool:
        list(pool.map(lambda job: fontmake(*job), [
            (f"{FILE}.designspace", "variable", variable),
            (ufo, "ttf", OUT / "static" / f"{FILE}-Regular.ttf"),
            (ufo, "otf", OUT / "static" / f"{FILE}-Regular.otf"),
        ]))
    chars = set(TTFont(variable).getBestCmap())
    ranges = {name: set(parse_unicodes(r.replace(",", " "))) for name, r in SUBSETS.items()}
    if lost := chars - set().union(*ranges.values()):
        sys.exit(f"In no subset: {sorted(map(hex, lost))}")
    folder = OUT / "web"
    folder.mkdir()
    web(variable, folder / f"{FILE}.woff2", chars)
    for name, r in ranges.items():
        web(variable, folder / f"{FILE}-{name}.woff2", chars & r)
    (folder / f"{FILE}.css").write_text(css(), encoding="utf-8", newline="\n")
    for f in sorted(OUT.rglob("*.*")):
        print(f"{f.relative_to(ROOT).as_posix():45} {f.stat().st_size / 1000:6.1f} kB")


if __name__ == "__main__":
    main()
