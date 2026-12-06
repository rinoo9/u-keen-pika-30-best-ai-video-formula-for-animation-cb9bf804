import os

FORMULA = (
    "THE MILO FORMULA - Character: Milo, a retired moon-lighthouse keeper: "
    "brass diving helmet, patched teal coat, one red scarf. "
    "1) MASTER PROMPT: 'Milo the moon-lighthouse keeper, [ACTION], brass helmet, "
    "teal coat, red scarf, soft moonlight, painterly 2D, 24fps' - same block every "
    "scene, only [ACTION] changes. "
    "2) WORKFLOW: storyboard 6 beats, keyframes first, interpolate 2 seconds per "
    "beat, upscale once at the end. "
    "3) TOOLS: image model for keys, video model for motion, one DAW for the score. "
    "4) SETTINGS: seed 42, 16:9, cool-blue grade with one warm lamp glow. "
    "5) CHARACTER LOCK: pin Milo's reference sheet in every prompt; negative prompt "
    "'no extra limbs, no face change'. "
    "6) SOUND LOCK: one 90bpm bed, one narrator voice, one reused foley list. "
    "7) QUALITY LOCK: check each scene against the sheet - if the scarf is not red, "
    "regenerate. Consistency is a checklist, not luck."
)


def main():
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, "formula must be 1-1000 chars"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    os.makedirs(out_dir, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print("wrote", len(text), "chars to", path)


if __name__ == "__main__":
    main()
