#!/usr/bin/env bash
# Usage: bash tools/levels_final.sh  -> asr/beat/LEVELS_FINAL.tsv (I LUFS, TP dBFS, noise floor dB) on the exact final cut windows
out=asr/beat/LEVELS_FINAL.tsv
printf 'beat\tfile\tin\tout\tI_LUFS\tTP_dBFS\tnoise_floor_dB\n' > "$out"
while IFS=$'\t' read -r b f i o; do
  [ -e "yt/$f" ] || { printf '%s\t%s\t%s\t%s\tMISSING\n' "$b" "$f" "$i" "$o" >> "$out"; continue; }
  d=$(python -I -c "print(round($o-$i,3))")
  e=$(ffmpeg -nostdin -hide_banner -ss "$i" -t "$d" -i "yt/$f" -vn -af ebur128=peak=true -f null - 2>&1 | tail -20)
  I=$(echo "$e" | grep -E '^ +I:' | tail -1 | awk '{print $2}'); TP=$(echo "$e" | grep -m1 'Peak:' | awk '{print $2}')
  nf=$(ffmpeg -nostdin -hide_banner -ss "$i" -t "$d" -i "yt/$f" -vn -af astats=measure_overall=Noise_floor:measure_perchannel=none -f null - 2>&1 | grep -m1 'Noise floor dB' | awk '{print $NF}')
  printf '%s\t%s\t%s\t%s\t%s\t%s\t%s\n' "$b" "$f" "$i" "$o" "$I" "$TP" "$nf" >> "$out"
done <<'LIST'
1 U1	FWJVFJXMqPU_s1500-1620.mkv	5.5	9.3
2 S	FWJVFJXMqPU_s0000-0200.mkv	53.7	60.1
3 G1	g4TDjwPRArg_s7670-7790.mkv	73.95	77.2
4 G3	g4TDjwPRArg_s7790-7910.mkv	60.3	66.0
4 G3 (fallback T1mK)	T1mKnXcwW3A_s155-314.mkv	3.9	9.6
5 U0	FWJVFJXMqPU_s1500-1620.mkv	3.0	5.5
6 U2	FWJVFJXMqPU_s1500-1620.mkv	9.3	12.2
7 U3	FWJVFJXMqPU_s1500-1620.mkv	17.0	20.5
8 T	FWJVFJXMqPU_s1500-1620.mkv	37.2	43.0
9 P	FWJVFJXMqPU_s1500-1620.mkv	47.5	52.8
LIST
cat "$out"
