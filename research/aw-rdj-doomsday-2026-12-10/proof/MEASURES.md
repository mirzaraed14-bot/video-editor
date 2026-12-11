# Measurements for VERDICT.md (10 Dec 2026, between 14:05 and 14:49 PKT by `date`, run silently with ffprobe / ffmpeg -f null; nothing played)

- **ffprobe:**
  - `src/jjUSEN4UR78_pubity-london.mkv`: h264 1080x1920, 25 fps, stream 2,710,776 b/s, 24.73 s.
  - `src/rTeQVm19__4_goop-beat.mkv`: h264 1920x1080, 30000/1001 fps, stream 1,851,205 b/s, 100.06 s.
- **ebur128:**

  | Span | Integrated | LRA | Peak |
  |---|---|---|---|
  | Pubity 0.35-18.84 | −21.0 LUFS | 3.8 LU | −2.0 dBFS |
  | goop-beat 14.4-40.1 | −12.7 LUFS | 5.5 LU | +0.1 dBFS |
  | goop-beat 64.5-91.6 | −13.9 LUFS | 5.3 LU | +0.1 dBFS |

- **astats (goop-beat 14.4-97.6):** peak level +0.093 dB, peak count 2, flat factor 0.000, over 3,669,120 samples. No flat-topped clipping.
- **Rome nzDWlp5nZ5A volumedetect 14:05:** mean −15.9 dB, max −2.2 dB.
- **Pubity title card** (frames at 1, 3 and 6 s): the white box rows are at y1214-1388/1390. The dark header above it starts at about y1080 (1 fps sheet).
