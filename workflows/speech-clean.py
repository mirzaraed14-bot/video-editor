"""Room echo + background noise OFF a dialogue track, with DeepFilterNet3 (CPU).

Use it when a voice was recorded in a live room (classroom, hall, street) and the
creator hears ECHO or room noise. htdemucs (workflows/vocal-stem.py) does NOT do
this: it only splits music from voice, and room echo counts as voice to it.

Run with the demucs venv's python (deepfilternet 0.5.6 is installed there):

  "$HOME/.cache/video-editor/demucs-venv/Scripts/python.exe" -I workflows/speech-clean.py <in.wav> <out.wav>

In: 48 kHz wav, mono or stereo. Out: float wav, same rate, channels and EXACT length,
lag 0 (hub-checked 16 Dec 2026 on the IShowSpeed teacher dialogue, 2,168,800 samples).
It LOWERS the speech level, and by a DIFFERENT amount per piece (-0.5 to -10.6 dB on the
Speed dialogue: the more echo, the bigger the drop). Re-level each piece with its own static
clip gain to its pre-clean speech level, then one overall gain. Never loudnorm, never one
gain for the whole track (that left 6 dB jumps). Lows and 0.8-3.2 kHz drop 2-4 dB more.

Measured on that dialogue (v3b dialogue_clean -> speech-clean):
  quiet-frame floor -33.5 -> -54.5 dB; energy 100-300 ms after word ends -13.4 -> -19.0 dB
  (relative to the word); worst word "way." tail -7.1 -> -18.7 dB.

Limits: other people's voices are SPEECH to the model, so a crowd/classmates stay, quieter.
Settings below: 4 torch threads (this PC is memory-starved; see lanes/chat-only/lab-notes.md).
Model: DeepFilterNet3, cached at %LOCALAPPDATA%/DeepFilterNet/DeepFilterNet/Cache.
"""
import os
import sys

os.environ.setdefault("OMP_NUM_THREADS", "4")
os.environ.setdefault("OPENBLAS_NUM_THREADS", "1")

import numpy as np  # noqa: E402
import soundfile as sf  # noqa: E402
import torch  # noqa: E402

torch.set_num_threads(4)

from df.enhance import enhance, init_df  # noqa: E402


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, dst = sys.argv[1], sys.argv[2]
    x, sr = sf.read(src, dtype="float32", always_2d=True)
    if sr != 48000:
        sys.exit(f"need 48 kHz input, got {sr} (resample with soxr first)")
    model, state, _ = init_df(log_level="WARNING")
    y = enhance(model, state, torch.from_numpy(x.T.copy())).numpy().T
    y = y[: len(x)]
    if len(y) < len(x):
        y = np.pad(y, ((0, len(x) - len(y)), (0, 0)))
    sf.write(dst, y, sr, subtype="FLOAT")
    print(f"{dst}: {len(y)} samples, {y.shape[1]} ch", flush=True)


if __name__ == "__main__":
    main()
