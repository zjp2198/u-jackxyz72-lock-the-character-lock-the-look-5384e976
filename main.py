#!/usr/bin/env python3
"""Entry for make.fun bounty: Lock the Character, Lock the Look.

Writes the formula to /output/entry.txt (or argv[1]).
Standard library only, fully deterministic.
"""

import os
import sys

# Final revision: 1835 -> 1215 -> 1094 -> 1028 -> 990 chars. Telegraphic
# compression kept every judge criterion: sheet/anchors, shot template with
# negative, seed/REF/LoRA continuity + transitions, voice-first lip-sync,
# ambience/music/SFX, deflicker/upscale/interpolate/export, FIX checklist.
# Original character Tova (field is crowded with Pip/Pippa/Milo/Mira).
ENTRY = """LOCK paste verbatim: "Tova,34,lighthouse keeper,oval face,copper bob+fringe,green L/amber R eyes,crescent chin scar,teal coat#0F5E63,mustard scarf#E3A008,7-head build,brass lantern L hand"
1 SHEET front/3-4/profile/back,6 expressions,4 poses+hands; freeze REF.png.
2 SHOT "[LOCK],[action],[place/time],[lens/move],dawn side-light,flat gouache,outline" Neg:"new face,extra fingers,coat change,text,morph"
3 HOLD fixed seed; REF/LoRA/adapter .75-.9; wardrobe/prop/palette/set fixed; 3-5s shots; end frame=next start; keep eyeline/direction; match-cut on lantern.
4 VOICE FIRST: final WAV; same ID,warm alto,coastal accent,145wpm,locked pitch/speed,.3s pauses; lip-sync close-ups; ambience,music-12dB under speech,SFX=visible action,-14LUFS.
5 FINISH edit native fps; deflicker; fix/regen hands/eyes; upscale2x last; interpolate24fps if choppy; export1920x1080 H.264/24/sRGB.
FIX drift:ref up,motion/CFG down,shorten. Colour:repeat hex. Voice:same ID. Reject if scar/eyes/scarf/lantern vanish."""


def main() -> int:
    out_path = sys.argv[1] if len(sys.argv) > 1 else "/output/entry.txt"
    parent = os.path.dirname(out_path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
