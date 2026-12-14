"""Write the Ondra character-lock AI video formula to /output/entry.txt."""

import os
from pathlib import Path

ENTRY = """ONDRA LOCK: swap anchors,keep locks.
1 SHEET: front/¾/profile/back,expressions,poses. Anchors—Ondra:3.5 heads,round face,copper bob+teal braid left,amber eyes,5-freckle arc,mustard coat,brass compass/red cord. Lock palette/outfit/props.
2 SHOT:'[anchors verbatim]+[action]+[place]+[lens/move]+[light]+gouache,outline;negative:redesign,extra fingers,text,clothes morph.' 3–5s,1 verb.
3 CONTINUITY: sheet=ref/shot(.75–.9),same seed;LoRA/adapter from 20–30 crops if avail. Lock wardrobe/props/bg;chain last frames,match eyeline/direction;vary action/camera.
4 SOUND: 1 voice profile(alto,145wpm);record dialogue first,cut to it,≤12 words/line;front CU+vowel mouth shapes for lip-sync;ambience bed,music −18dB,SFX on contact.
5 FINISH: gen720p,sheet-overlay check(silhouette/braid/coat),inpaint drift/artifacts,not re-rolls;edit→2×upscale,interpolate pans→24fps,deflicker;export H.264 1080×1920.
FIX: drift→↑ref/shorten;morph→anchors+mask;voice→same profile;flicker→lock seed/bg;sync→fewer words."""


def main() -> None:
    assert 1 <= len(ENTRY) <= 999, f"entry must fit the 1000-character gate: {len(ENTRY)}"
    assert ENTRY.strip() == ENTRY
    output = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"\n[{len(ENTRY)} characters]")


if __name__ == "__main__":
    main()
