set -e
draw_view(){
./studioP4 "$1" "$2" "$3" "$4" > "P4v$1.ppm"
sips -s format png "P4v$1.ppm" --out "../K65_Palm_P4/$5.png"
}
draw_view 3 1632 932 10 Palm
draw_view 2 1560 858 9 Exploded
draw_view 0 1570 1100 7 Together
draw_view 6 1380 746 8 Joint
draw_view 7 1230 670 10 Screw
