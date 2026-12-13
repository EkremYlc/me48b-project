#!/usr/bin/env bash
# Writes every 5 s how much the simulations on this Mac use, until none is left:  bash kaynak_olc.sh OUT.csv
# cpu: 100 = one core. memory: resident, so shared pages are counted more than once.
echo "time,simulations,gazebo_cpu,all_cpu,all_memory_mb,mac_free_memory_percent" > "$1"
while pgrep -f gzserver.real > /dev/null; do
  free=$(memory_pressure | awk '/free percentage/ {gsub("%","",$NF); print $NF}')
  ps -Ao pcpu,rss,command | awk -v t="$(date +%H:%M:%S)" -v f="$free" '/ros_noetic/ && !/awk/ {c+=$1; m+=$2; if ($3 ~ /gzserver.real/) {n++; g+=$1}}
    END {printf "%s,%d,%.0f,%.0f,%.0f,%s\n", t, n, g, c, m/1024, f}' >> "$1"
  sleep 5
done
