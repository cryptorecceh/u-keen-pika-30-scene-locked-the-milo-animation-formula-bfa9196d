#!/usr/bin/env python3
"""Scene-Locked: The Milo Animation Formula.

A single-file program that writes the studio formula for Milo the Orange
Cat and the Rain Lantern to /output/entry.txt.

The formula itself is the entry: one verbatim LOCK block pasted into
every scene prompt, one prompt template, one sound lock, one tool chain
with fixed settings, a six-step workflow, and the five scenes of the
story from the first rainy street to the lantern's glow.

Pure Python standard library only. No network, no input files, no
third-party packages. Deterministic: the same bytes on every run.
"""

import sys
from pathlib import Path

FORMULA = """SCENE-LOCKED MILO FORMULA
LOCK: Milo=orange tabby, amber eyes, white chest, green scarf, 1:1.2 head:body, cel 3D, #E8823A, outline 2px; paste verbatim in EVERY scene prompt; seed 42 + milo_ref.png always.
TEMPLATE: '[LOCK] [action], [setting], 16:9, 24fps, teal rain grade, lantern glow #FFB347, [camera], Pika 2.2'.
SOUND: rain loop -18dB + lantern hum 120Hz -24dB every scene; piano 80bpm C major +3dB at glow; voice WarmTom, whispers at lantern.
TOOLS: Pika 2.2 (1080p, 24fps, motion 5, cfg 7, seed 42) + ElevenLabs WarmTom + CapCut; mix -14 LUFS.
WORKFLOW: 1 sheet+ref 2 gen 3 compare vs LOCK 4 re-gen on drift 5 assemble 6 loudness check.
SCENES: S1 rainy street, Milo under awning, lantern dark, push-in. S2 alley puddles catch first flicker, tracking. S3 shop window, lantern catches, slow orbit. S4 Milo carries lantern home, rain softens, crane up. S5 lantern glow lights street gold, friends gather, wide hold.
CHECK: scarf/eyes/hum/glow identical every scene; never reword LOCK."""

DEFAULT_OUT = "/output/entry.txt"
MIN_CHARS = 1
MAX_CHARS = 1000


def problems(text):
    """Return the list of gate problems in text (empty means it passes)."""
    found = []
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        found.append("length %d outside %d..%d" % (len(text), MIN_CHARS, MAX_CHARS))
    if text != text.strip():
        found.append("leading or trailing whitespace")
    if not text.strip():
        found.append("blank entry")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        found.append("not UTF-8: %s" % exc)
    return found


def selftest():
    issues = problems(FORMULA)
    print("chars=%d bytes=%d lines=%d issues=%s"
          % (len(FORMULA), len(FORMULA.encode("utf-8")),
             FORMULA.count("\n") + 1, issues or "none"))
    return 1 if issues else 0


def emit(out_path):
    issues = problems(FORMULA)
    if issues:
        print("refusing to write: " + "; ".join(issues), file=sys.stderr)
        return 1
    target = Path(out_path)
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(FORMULA, encoding="utf-8")
    written = target.read_text(encoding="utf-8")
    if written != FORMULA:
        print("written file differs from formula", file=sys.stderr)
        return 1
    print("wrote %s (%d chars, %d bytes, read-back verified)"
          % (target, len(FORMULA), len(FORMULA.encode("utf-8"))))
    return 0


def main(argv):
    if "--selftest" in argv:
        return selftest()
    out = DEFAULT_OUT
    if "--out" in argv:
        idx = argv.index("--out")
        if idx + 1 >= len(argv):
            print("--out needs a path", file=sys.stderr)
            return 2
        out = argv[idx + 1]
    return emit(out)


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
