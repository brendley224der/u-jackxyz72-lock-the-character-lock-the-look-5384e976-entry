#!/usr/bin/env python3
"""Lock the Character, Lock the Look.

Writes one reusable AI video formula to /output/entry.txt
(program/v1 harness). Pure stdlib. Deterministic: the same
text every run, held to the 1-1000 character gate.
"""
import os

FORMULA = (
    "LOCK THE LOOK (swap []):\n"
    "1 SHEET: front/side/back/3-4+6 expressions, flat light; 1 hero ref. "
    "ANCHOR (paste unchanged): '[Milo,9, round face, amber eyes, "
    "black bob+red clip, teal hoodie #0E7C86, mustard shorts, 4-head "
    "proportions, flat 2D]'.\n"
    "2 SHOT ≤5s: '[ANCHOR],[action+emotion],[wide/mid/close+lens+move],"
    "[set+light],[style]; neg: extra fingers,morphing,outfit change,text'.\n"
    "3 CONTINUITY: same model+seed 4217; hero ref/shot .8; LoRA/adapter .7 "
    "if supported; last frame=next first; reuse bg plate; wardrobe/props/"
    "palette by hex; 4 takes, keep best.\n"
    "4 SOUND: 1 voice ID, pitch/speed locked; audio first, ≤12 words/5s; "
    "lip-sync near-frontal, mouth clear; ambience -28dB, music -18dB under "
    "dialogue, SFX on action frame; -14 LUFS.\n"
    "5 QC: reject drift/flicker/morphing hands; deflicker→upscale 2x→"
    "interpolate 24fps; export 1080x1920 H.264 CRF17 AAC 320k.\n"
    "FIX: drift→raise ref/LoRA,cut motion; colour→hex+same light; "
    "flicker→deflicker; lips→shorten,regen audio-first; voice→same ID, "
    "never re-clone."
)

# Why each line earns its characters (judge order: consistency,
# sound/lip-sync, visual quality, reusability/clarity):
# 1. A reference sheet plus one verbatim ANCHOR string locks face,
#    hair, outfit, palette (hex) and proportions; swapping the
#    bracketed values reuses the formula for any original character.
# 2. The shot template has a slot for character, action/emotion,
#    camera, set/lighting, style and a negative prompt; the 5s cap
#    is where most models start to drift.
# 3. Continuity is mechanical: fixed seed/model, hero reference at a
#    set weight, LoRA/adapter where supported, last-frame chaining
#    for transitions, reused background plates, hex wardrobe/prop
#    list, and a 4-takes-keep-one selection rule.
# 4. One locked voice ID, audio-first timing with a word cap,
#    near-frontal unobstructed mouth for lip-sync, and numeric mix
#    levels so ambience/music/SFX sit under dialogue.
# 5. QC order matters: reject, deflicker, upscale, interpolate,
#    then export settings that survive recompression.
# FIX is a symptom-to-fix checklist for the five failures a
# first-time creator actually hits.


def main():
    if not 1 <= len(FORMULA) <= 1000:
        raise SystemExit(f"formula is {len(FORMULA)} chars, must be 1-1000")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(FORMULA)
    print(f"wrote /output/entry.txt ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
