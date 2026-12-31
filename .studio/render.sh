set -e
render_view() {
  ./studio "$1" "$2" "$3" "$4" > "$5.ppm"
  sips -s format png "$5.ppm" --out "../K65_R2/$5.png"
}
render_view 0 1728 1000 14 Assembly
render_view 1 1728 1080 14 Bottom
render_view 2 1728 1100 12 Exploded
render_view 3 1500 820 10 Rear
