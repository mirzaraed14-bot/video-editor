#!/usr/bin/env bash
# beat_lufs.sh: integrated loudness (EBU R128 "I") of every v0.2 beat span, silent (-f null). Output: asr/beat_lufs.txt
cd "$(dirname "$0")/.."
m() { # label file file_start in out
  ss=$(python -I -c "print(round($4-$3,3))"); t=$(python -I -c "print(round($5-$4,3))")
  I=$(ffmpeg -hide_banner -nostats -ss "$ss" -t "$t" -i "$2" -vn -af ebur128 -f null - 2>&1 | grep -E "^\s+I:" | tail -1 | awk '{print $2}')
  printf "%-6s %-48s %10s -> %-10s I = %s LUFS\n" "$1" "$(basename "$2")" "$4" "$5" "$I"
}
V=clips/nickvod_2946220229
{
m A1  ${V}_v31040-31100.mp4 31039.985 31066.27 31068.05
m A2  ${V}_v31225-31290.mp4 31225.963 31258.33 31260.91
m A3  ${V}_v31225-31290.mp4 31225.963 31281.22 31282.44
m A4  ${V}_v31820-31930.mp4 31819.985 31834.43 31837.63
m A5b ${V}_v31820-31930.mp4 31819.985 31915.82 31918.40
m A6  ${V}_v32210-32320.mp4 32209.985 32307.50 32310.53
m A7  ${V}_v32860-33321.mp4 32859.985 32897.20 32905.44
m A8a ${V}_v32860-33321.mp4 32859.985 32929.06 32932.92
m A8b ${V}_v32860-33321.mp4 32859.985 32932.92 32938.00
m A8c ${V}_v32860-33321.mp4 32859.985 32949.42 32956.31
m A8d ${V}_v32860-33321.mp4 32859.985 32957.79 32959.15
m A9  ${V}_v32860-33321.mp4 32859.985 33121.90 33124.46
m A10 ${V}_v32860-33321.mp4 32859.985 33128.66 33130.44
m A12 ${V}_v32860-33321.mp4 32859.985 33142.41 33145.47
m A13 ${V}_v32860-33321.mp4 32859.985 33180.98 33182.93
m A14 ${V}_v32860-33321.mp4 32859.985 33285.38 33288.22
m J11b clips/yt/Qi_Bn9NitAY.mp4 0 42.93 44.36
m JoeD clips/yt/9oT33G3dUB0.mp4 0 13.27 18.97
} > asr/beat_lufs.txt
cat asr/beat_lufs.txt
