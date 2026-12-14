#!/usr/bin/env python3
"""Reusable formula for locking an original animated character + voice."""
import os

ENTRY = (
    "LOCK-CHARACTER: 1) Identity sheet: name, age/build, face, skin, hair, eyes, "
    "signature outfit/colors, props, 3 expressions, front/side/3-4 views, plain bg; "
    "use as reference every scene. 2) Anchor (paste verbatim): 'same character as "
    "reference, identical face/hair/outfit/proportions/style; only pose/action/bg change.' "
    "3) Scene: [anchor]+[one action]+[place]+[camera: size/angle/lens/move]+[light]+"
    "[mood]; one change/clip, 3-5s. 4) Continuity: fixed seed/model/aspect/style; "
    "wardrobe/palette locked; last frame = next start frame; track direction/props/time. "
    "5) Voice: one voice ID, fixed pitch/speed/emotion; audio first, short lines, "
    "lip-sync, mouth visible, no overlap. 6) QC/export: check face/hands/outfit drift; "
    "reject morphs; upscale last; same fps/resolution/color, -14 LUFS. 7) Fixes: "
    "drift=stronger ref/less motion; outfit change=restate anchors; bad lips=shorter "
    "line/frontal; flicker=less camera move, higher consistency."
)


def main():
    print(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()
