cd "X:/Claude Projects/video-editor-client/video-editor/research/aw30-gta6/nick"
: > dl.log
while read c id; do
  [ -f clips/${c}_${id}.mp4 ] && continue
  url=$(grep "^$id|" list_$c.txt | head -1 | cut -d'|' -f2)
  if [ -z "$url" ]; then echo "NOURL $c $id" >> dl.log; continue; fi
  out=$(yt-dlp -o "clips/${c}_${id}.%(ext)s" "$url" 2>&1)
  if [ -f clips/${c}_${id}.mp4 ]; then echo "OK $c $id" >> dl.log; else echo "FAIL $c $id $(echo "$out"|tail -1)" >> dl.log; echo "$out" | grep -qE "403|429|Forbidden|Too Many|bot" && { echo "BLOCK" >> dl.log; break; }; fi
  sleep 5
done < targets.txt
echo DONE >> dl.log
