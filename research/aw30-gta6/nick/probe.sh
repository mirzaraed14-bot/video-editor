cd "X:/Claude Projects/video-editor-client/video-editor/research/aw30-gta6/nick"
for f in clips/*.mp4; do b=$(basename $f .mp4)
 [ -f frames/$b.info ] && continue
 d=$(ffprobe -v error -select_streams v:0 -show_entries stream=width,height,r_frame_rate:format=duration -of csv=p=0 $f | tr '\n' ' ')
 dur=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)
 fps=$(awk -v d=$dur 'BEGIN{printf "%.4f", 6/d}')
 ffmpeg -v error -y -i $f -vf "fps=$fps,scale=480:-1,tile=3x2" -frames:v 1 -q:v 3 frames/$b.jpg
 L=$(ffmpeg -nostats -i $f -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | grep "I:" | tail -1)
 echo "$b | $d | $L" > frames/$b.info
done
