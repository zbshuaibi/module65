set -e
draw_view(){
./studioP "$1" "$2" "$3" "$4" > "P$1.ppm"
sips -s format png "P$1.ppm" --out "../K65_Palm/$5.png"
}
draw_view 0 1650 1180 11 Together
draw_view 2 1560 850 9 Exploded
draw_view 3 1540 900 10 Palm
