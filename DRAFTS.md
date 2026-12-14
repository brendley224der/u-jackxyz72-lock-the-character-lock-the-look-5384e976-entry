# Drafts — Lock the Character, Lock the Look

Gate: /output/entry.txt, UTF-8, 1-1000 characters. Judge order:
(1) on-subject reusable formula, (2) character consistency,
(3) sound/lip-sync, (4) visual quality/QC/export,
(5) reusability: shot template + troubleshooting, no guessing.

Design choices:
- One original example character with fill-in slots, so a first-time
  creator can copy it verbatim and swap the bracketed anchors.
- Every section carries a checkable default: fixed seed, reference
  weight, LoRA weight, shot length, takes per shot, dialogue word
  cap, mix levels in dB/LUFS, upscale/interpolation order, export
  codec settings. No general advice.
- Continuity is mechanical: paste the anchor string unchanged into
  every prompt, chain last-frame to next first-frame, reuse the
  background plate, keep a wardrobe/prop list with hex colours.
- Sound is audio-first: lock one voice ID, record/generate dialogue
  before animating, keep the mouth visible and near-frontal for
  lip-sync lines, cue SFX on the action frame.
- Troubleshooting is symptom -> fix pairs a creator can scan:
  face drift, outfit colour shift, flicker, morphing hands,
  lip-sync slip, voice change.

Rejected: naming specific paid tools as requirements (locks the
formula to one vendor; weights/seeds transfer across tools).
Rejected: a long story example (eats characters the checklist needs).
