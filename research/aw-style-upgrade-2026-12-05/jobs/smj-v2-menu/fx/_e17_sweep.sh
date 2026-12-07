cd "X:/Claude Projects/video-editor-client/video-editor"
PY="$HOME/.cache/video-editor/whisperx-venv/Scripts/python.exe"
S=research/aw-style-upgrade-2026-12-05/jobs/smj-v2-menu
for c in 0.7 0.5 0.35 0.2; do
  E17_WHITE_CAP=$c E17_OUT=$S/work/e17/sw/cap_$c.mp4 bash projects/_onyx-batch2-2026-10/lock.sh gpu "$PY" $S/fx/e17_light_leak.py 21.50 22.00 2>&1 | tail -2
done
