set -e
for k in "$@"; do
 dir="../K65_Palm_Study/$k"
 python3 prepstudy.py "$k" > "mesh$k"
 for i in 3 0 5; do
  if [ "$i" = 3 ]; then W=1330; H=715; spp=9; nm=Palm; fi
  if [ "$i" = 0 ]; then W=1150; H=792; spp=5; nm=Together; fi
  if [ "$i" = 5 ]; then W=1220; H=610; spp=6; nm=Top; fi
  ./studioStudy "$i" "$W" "$H" "$spp" > "V$k$i.ppm"
  sips -s format png "V$k$i.ppm" --out "$dir/$nm.png"
  sips -Z 720 "$dir/$nm.png" --out "study$k$i.png"
 done
done
