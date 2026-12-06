#!/usr/bin/env bash
# run_recipe.sh: 2 s anchor test of PHM 1301.5-1303.5 (red seat) through Affan's own Topaz recipe (topaz_his.py: stab + chr-2 + iris-3, then prob-4),
# silent (-an), under BOTH locks. Then a 1:1 sheet against the approved Prince ABC panels.
set -u
ROOT="/x/Claude Projects/video-editor-client/video-editor"
ASR="$ROOT/projects/_onyx-batch9-2026-11/reactions/.asr-lock"
GPU="$ROOT/projects/_onyx-batch2-2026-10/.locks/gpu.lock"
TAG="aw-theory-book recipe test"
me="$$ $TAG (Topaz 2 s)"
OUT="$ROOT/research/aw-theory-book-2026-12-05/redo/proof/recipe"
cd "$OUT" || exit 1
SRC="E:/Bullshit Folder/Henry/Michael Jackson - Private Home Movies (Full Version).mp4"
ffmpeg -hide_banner -loglevel error -nostdin -y -ss 1301.5 -t 2 -i "$SRC" -an -vf "crop=608:1080:416:0,scale=1080:1920:flags=lanczos" -c:v prores_ks -profile:v 3 -pix_fmt yuv422p10le recipe_in.mov || { echo "crop failed"; exit 2; }
take() { n=0; while ! mkdir "$1" 2>/dev/null; do sleep 10; n=$((n+1)); if [ $n -gt 60 ]; then echo "lock wait > 10 min: $1 held by $(cat "$1/owner" 2>/dev/null)"; exit 4; fi; done; echo "$me $(date '+%F %T')" > "$1/owner"; }
release() { for d in "$GPU" "$ASR"; do grep -q "$TAG" "$d/owner" 2>/dev/null && rm -rf "$d"; done; }
trap release EXIT
take "$ASR"; take "$GPU"
free=$(powershell -NoProfile -Command "[int]((Get-CimInstance Win32_OperatingSystem).FreePhysicalMemory/1KB)")
echo "free RAM ${free} MB"
if [ "${free:-0}" -lt 3000 ]; then echo "ABORT: free RAM < 3 GB"; exit 3; fi
python -I "X:/Claude Projects/video-editor-client/video-editor/projects/aw-code-trial-parents/stageB/topaz_his.py" "X:/Claude Projects/video-editor-client/video-editor/research/aw-theory-book-2026-12-05/redo/proof/recipe/recipe_in.mov" "X:/Claude Projects/video-editor-client/video-editor/research/aw-theory-book-2026-12-05/redo/proof/recipe" phm1302 2>&1 | tail -12
echo "topaz rc ${PIPESTATUS[0]}"
release
PR="X:/Claude Projects/Exports/Why Michael Jackson's Son Had To Step Outside.mov"
uv run --offline "$ROOT/research/deep-research-2026-11-14/hp-films/tools/anchor_1to1.py" recipe_anchor_1to1.jpg "Prince ABC 25.0|$PR|25.0|final" "Prince ABC 32.5|$PR|32.5|final" "PHM 1302 Lanczos only|recipe_in.mov|0.5|final" "PHM 1302 Iris only|phm1302_stab_chr2_iris3.mov|0.5|final" "PHM 1302 Iris+Proteus|phm1302_stab_chr2_iris3_prob4.mov|0.5|final" 2>&1 | tail -8
echo "sheet rc ${PIPESTATUS[0]}"
