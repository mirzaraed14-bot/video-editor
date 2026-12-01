---
name: feedback-clean-hiss-in-samples
description: "Onyx samples ship with the voice denoised: he heard background hiss in the Fashion Neurosis sample; measure the FINAL gap floor, use the fixed-profile denoiser, never afftdn"
metadata:
  node_type: memory
  type: feedback
  originSessionId: 20cad588-9937-4080-8e5e-b0fa7992e2d2
  modified: 2026-11-26T23:57:23.899Z
---

Affan (2026-11-27, on the Fashion Neurosis sample): "clean the audio also it has bg noise". The hiss was the room floor BETWEEN phrases (-60 dBFS in the voice, +9 dB by the mix gain = -51 in the final, speech near -14), not noise under speech.

**Why:** he hears it on the delivered file, and the kit's static chain (gain + limiter) raises the floor with the voice. It is not caught by a "speech is clear" check.

**How to apply:** on every Onyx sample (and any sample-like cut with a room floor) measure the quietest 10 % of 50 ms frames of the FINAL mix; if the floor is above about -60 dBFS, run the cut's voice through `denoise_voice.py` once (fixed noise profile from the clip's own gaps, 14 dB max, zero latency, shared gain on both channels; first copy `projects/fashion-neurosis-petra-collins/work/cut/denoise_voice.py`, later `presets/youtube-shorts/onyx-samples-youtube/kit/denoise_voice.py`) and point the spec's `audio.voice` at the output. NEVER ffmpeg `afftdn`/`anlmdn` (afftdn shifts audio 1198 samples = a lip-sync break and the floor flutters). Verify without listening (lag 0, length exact, speech-frame deltas, residual spectrogram has no formants) and tell him it was verified by measurement, not by ear. Details: [[feedback-work-in-silence]] for why nothing is played; the kit LESSONS entry "2026-11-27 · fashion-neurosis-petra-collins".
