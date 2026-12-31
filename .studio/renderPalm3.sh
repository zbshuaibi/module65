set -e
draw_view(){
./studioP3 "$1" "$2" "$3" "$4" > "P3v$1.ppm"
sips -s format png "P3v$1.ppm" --out "../K65_Palm_P3/$5.png"
}
draw_view 3 1632 932 14 Palm
draw_view 4 1500 420 10 Bridge
draw_view 2 1560 858 9 Exploded
draw_view 0 1570 1100 9 Together
draw_view 6 1380 746 16 Joint
