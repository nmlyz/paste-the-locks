#!/usr/bin/env python3
"""paste-the-locks: one locked animation formula, written to one file.

Character, sound and quality stay fixed because the locks are pasted
verbatim into every scene, never retyped. No network, no randomness,
and no clock reading: every run produces exactly the same bytes.
"""

import os
import sys

MAX_CHARS = 1000

TEXT = """Paste locks; never retype.
Tools: Midjourney sheet>Kling img2vid>ElevenLabs>Suno>CapCut.
CHARACTER: sheet (front/side/back, expressions, palette); best=REF.png. Every prompt: 'Milo, small orange tabby, big green eyes, blue knitted scarf, Pixar-style 3D'+REF (high)+seed 4217. Reject changed stripes/eyes/scarf.
TEMPLATE: [Milo]+[action]+[place/light]+'9:16 1080x1920, 24fps, soft warm light, gentle rain, smooth slow motion, no text'; neg: morphing, extra limbs, flicker, style change.
SOUND: one ElevenLabs voice ID=Milo's warm meow; rain -18dB all scenes; one Suno piano motif, only volume/brightness rise; no new instruments.
FLOW: sheet>REF>stills (approve Milo)>animate 5s, low motion, locked cam/slow push>voice/SFX>music>H.264. Scene N last frame=N+1 first-frame ref.
SCENES: 1+'walks alone, unlit lantern, dim blue rain' 2+'lantern glows gold, rain=sparkles, looks up' 3+'friends under one big umbrella share light'.
CHECK: same face/scarf/seed/voice/motif/style x3; drift: redo from REF."""


def audit(text):
    """Return a list of gate violations for the formula."""
    violations = []
    if not 1 <= len(text) <= MAX_CHARS:
        violations.append("the formula is outside the 1-1000 character gate")
    if not text.strip():
        violations.append("the formula is only white space")
    for lock in ("REF.png", "seed 4217", "voice ID", "1080x1920", "24fps"):
        if lock not in text:
            violations.append(f"the formula lost its {lock} lock")
    for scene in ("1+'walks alone", "2+'lantern glows", "3+'friends under"):
        if scene not in text:
            violations.append(f"the formula lost scene {scene[0]}")
    return violations


def main():
    violations = audit(TEXT)
    if violations:
        for violation in violations:
            print(violation, file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    payload = TEXT.encode("utf-8")
    with open(target, "wb") as handle:
        handle.write(payload)
    try:
        os.chmod(target, 0o644)
    except OSError:
        pass
    with open(target, "rb") as handle:
        if handle.read() != payload:
            raise OSError("written bytes differ from the formula")
    print(f"formula ready: {len(TEXT)} characters at {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
