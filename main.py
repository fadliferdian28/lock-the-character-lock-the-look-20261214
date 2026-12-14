import os

# One reusable formula for keeping an animated character on model:
# anchor sheet first, then the same identity string in every shot,
# one voice made once, and a fixed finish. Fill the brackets once.
# The order matters: identity is locked before any shot is made,
# sound is locked before dialogue is timed, and the finish is a
# fixed export recipe rather than a per-shot judgement call.
ENTRY = (
    "LOCK IT: fill [] once, reuse verbatim.\n"
    "1 ANCHOR: [Name] sheet front/side/back+expressions=ref.png. "
    "Identity, never reword: '[age/build, face, eyes, hair, skin, "
    "outfit+hex palette, head:body 1:6, prop]'. LoRA on 15-25 crops "
    "(0.7-0.9), else attach ref.png always.\n"
    "2 SHOT: '[identity], [action+mood], [camera size/angle/lens], "
    "[place+props], [lighting], [style: flat 2D, bold outline, cel "
    "shade], seed [fixed], 16:9'. Negative: 'new face/hair/outfit, "
    "extra fingers, morphing, text, flicker'.\n"
    "3 CONTINUITY: same seed/outfit/palette/prop side; end-frame "
    "N=start ref N+1; match eyeline/direction; one change/retry.\n"
    "4 SOUND: one voice [age/pitch/accent,150wpm] once; all lines one "
    "session, -14 LUFS, on mouth-open frames+lip-sync; ambience "
    "-24dB, music -18dB under speech, SFX on action.\n"
    "5 FINISH: best take, deflicker, inpaint hands/face, upscale 2x, "
    "interp. 24fps, H.264 1080p CRF18/AAC192k.\n"
    "FIX drift: raise ref/LoRA, shorten shot; outfit: identity "
    "first; voice: never re-clone; flicker: less motion."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
