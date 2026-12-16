"""Voice-only stem from any audio or video, with Meta's htdemucs on the CPU.

Use it when the source footage has music, crowd or room noise UNDER the voice and
the Short must keep only the speaker (plus our own SFX, mixed in afterwards).

Run it with the demucs venv's python (not uv, not the project venv):

  "$HOME/.cache/video-editor/demucs-venv/Scripts/python.exe" -I workflows/vocal-stem.py <in> <out_dir>

Writes <out_dir>/vocals.wav and <out_dir>/no_vocals.wav at the INPUT's sample rate
(48 kHz in, 48 kHz out), same channel count, same sample length as the input audio.

Model: htdemucs (~81 MB, Hugging Face cache adefossez/HTDemucs), downloaded with
Affan's OK on 16 Dec 2026. Speed on this PC: about 1 s of CPU per 1 s of audio.

CRASH FIX (16 Dec 2026, DESKTOP-HAO8CS1): torch 2.3.1+cpu access-violates inside
nn.MultiheadAttention's native fast path at the default 20 threads. Four threads
plus the MHA fast path switched off runs clean. Both are set below, before import.

Quality limits: the vocal stem keeps the voice's own ROOM ECHO (reverb is part of
the voice to the model) and keeps other people's voices (a crowd shouting is
"vocals"). Measure, never listen: gap floor of the final mix, stem LUFS, and lag.
"""
import os
import subprocess
import sys
import tempfile

os.environ.setdefault("OMP_NUM_THREADS", "4")
os.environ.setdefault("MKL_NUM_THREADS", "4")

import torch  # noqa: E402

torch.set_num_threads(4)
torch.backends.mha.set_fastpath_enabled(False)

from demucs.apply import apply_model  # noqa: E402
from demucs.audio import save_audio  # noqa: E402
from demucs.pretrained import get_model  # noqa: E402


def probe(path):
    out = subprocess.run(
        ["ffprobe", "-v", "error", "-select_streams", "a:0", "-show_entries",
         "stream=sample_rate,channels", "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True).stdout.strip().split(",")
    return int(out[0]), int(out[1])


def main():
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    src, out_dir = sys.argv[1], sys.argv[2]
    os.makedirs(out_dir, exist_ok=True)
    sr_in, ch_in = probe(src)
    model = get_model("htdemucs")
    model.eval()
    msr = model.samplerate  # 44100
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "in.wav")
        subprocess.run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", src, "-map", "0:a:0",
                        "-ac", "2", "-ar", str(msr), "-c:a", "pcm_f32le", wav], check=True)
        import soundfile as sf
        data, _ = sf.read(wav, dtype="float32", always_2d=True)
        x = torch.from_numpy(data.T.copy())
        ref = x.mean(0)
        mean, std = ref.mean(), ref.std() + 1e-8
        with torch.no_grad():
            y = apply_model(model, ((x - mean) / std)[None], device="cpu", split=True,
                            overlap=0.25, progress=True)[0]
        y = y * std + mean
        vi = model.sources.index("vocals")
        stems = {"vocals": y[vi], "no_vocals": y.sum(0) - y[vi]}
        for name, t in stems.items():
            tmp = os.path.join(td, name + ".wav")
            # clip='none': demucs's default 'rescale' silently turns a hot stem down
            save_audio(t, tmp, samplerate=msr, as_float=True, clip="none")
            # back to the input's rate and channel count, padded/trimmed to the exact length
            n_out = round(x.shape[1] * sr_in / msr)
            dst = os.path.join(out_dir, name + ".wav")
            af = (f"aresample={sr_in}:resampler=soxr,apad=whole_len={n_out},"
                  f"atrim=end_sample={n_out}")
            cmd = ["ffmpeg", "-nostdin", "-v", "error", "-y", "-i", tmp, "-af", af,
                   "-ac", str(ch_in), "-c:a", "pcm_f32le", dst]
            subprocess.run(cmd, check=True)
            print(f"{name}: {dst}", flush=True)


if __name__ == "__main__":
    main()
