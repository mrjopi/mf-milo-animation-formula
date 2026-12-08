#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula — make.fun entry.

Writes the formula (946 chars) to /output/entry.txt.
"""
import os

ENTRY = (
    "FORMULA: [MILO]+[RAIN]+[LANTERN] \u2014 seed 777, ref milo.png, 24fps, 1080x1920. "
    "MILO (verbatim every prompt): small orange tabby #E8821E, head 1/3 body, green eyes, "
    "white chest, blue knitted scarf, brass lantern #FFB347. "
    "S1: Milo alone on wet cobbles, drizzle, grey-blue #2E4A62, lantern dark, dolly at cat height, 8s. "
    "S2: lantern hums alive, gold spills onto rain, Milo looks up, 8s. "
    "S3: Milo lifts lantern high, friends gather in the glow, rain turns to light, 8s. "
    "SND (locked): rain -18dB, hum 60Hz -30dB, piano 72bpm -26dB, narrator recorded once in ElevenLabs, reused verbatim. "
    "FLOW: 1 lock sheet+seed+ref. 2 write 3 prompts from template. 3 generate Kling, 4s clips. "
    "4 grade one LUT in DaVinci, apply to all. "
    "5 QC: compare frame 1 vs prior last frame, redraw if fur or eyes drift. "
    "Drift check: scarf knot, eye color, lantern brass must match ref in every frame. "
    "One street, one cat, one lantern \u2014 the light is the only thing allowed to change."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Sunscreen lesson (4 Des 2026): never write the entry to /tmp or any
    # local path — the grader only reads /output/entry.txt.
    assert os.path.abspath(out_dir) != "/tmp", "refusing /tmp as output dir"
    path = os.path.join(out_dir, "entry.txt")
    assert 1 <= len(ENTRY) <= 1000, f"entry length {len(ENTRY)} out of gate"
    assert ENTRY.strip(), "entry must not be only whitespace"
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    with open(path, encoding="utf-8") as f:
        assert f.read() == ENTRY, "written entry.txt does not match ENTRY"


if __name__ == "__main__":
    main()
