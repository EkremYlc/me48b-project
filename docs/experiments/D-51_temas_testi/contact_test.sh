#!/bin/bash
# D-51: start the mission robot in the mine (no navigation), run contact_test.py, stop everything.
eval "$(sed -n '/# >>> me48b >>>/,/# <<< me48b <<</p' ~/.bashrc)"
source ~/catkin_ws/devel/setup.bash
OUT=~/me48b_results/D-51_temas_testi
rm -rf "$OUT"; mkdir -p "$OUT"
W=$(rospack find me48b_worlds)/worlds/mine_dark.world
X=$(rospack find me48b_bringup)/urdf/me48b_husky.urdf.xacro
setsid roslaunch me48b_bringup sim.launch world:=$W husky_xacro:=$X wheel_multiplier:=1.2 low_laser:=true > "$OUT/sim.log" 2>&1 &
SP=$!
sleep 40
gz topic -l | grep -i contact
timeout 300 python3 /tmp/contact_test.py "$OUT"
kill -INT -$SP 2>/dev/null; sleep 10; kill -9 -$SP 2>/dev/null
pkill -u $USER -f "[g]zserver"; pkill -u $USER -f "[X]vfb :9"; pkill -u $USER -f "[r]osmaster"; sleep 1
pgrep -u $USER -l -f "[g]zserver|[r]oslaunch|[r]osmaster" || echo "stopped clean"
wc -l "$OUT/track.csv"; ls -la "$OUT"; head -c 1500 "$OUT/contacts.txt"
