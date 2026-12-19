# Final sunumu: konuşma metni

Sunum 15 dakika, üç kişi konuşuyor (hocanın 11 Aralık duyurusu: "15 minutes per team. All members present."). Canlı demo yok (K-043);
son slaytta kayıtlı video oynatılıyor. Slaytlar `slides.pptx` (14 slayt, `build_slides.js`).

## Süre planı

Konuşma hızı dakikada ~130 kelime alındı (tahmin; gerçek süre provada ölçülmeli). Toplam ~13 dakika; kalan ~2 dakika geçişler ve aksilik payı.

| Bölüm | Slaytlar | Konu | Kelime | Süre |
|---|---|---|---|---|
| 1. konuşmacı | 1–5 | Problem, robot, yazılım, ROS node grafiği | ~560 | ~4:20 |
| 2. konuşmacı | 6–9 | Kamera için keşif, hatalar, test dünyası, final değerlendirmesi | ~490 | ~3:50 |
| 3. konuşmacı | 10–14 | KPI'lar, harita ve kapsama, ilk deneme, sınırlar, video | ~480 + video 1:19 | ~5:05 |
| **Toplam** | | | ~1530 + video | **~13:15** |

Bölümlerin kime düşeceğine takım karar verir. Her bölümün sonunda bir sonraki konuşmacıya geçiş cümlesi var.
Prova ederken her bölüm kendi süresini ölçsün; planlanan süresini 20 saniyeden fazla geçen bölüm köşeli parantezli `[kısaltılabilir]` cümleleri atlasın.

---

## 1. konuşmacı: slayt 1–5 (~4:20)

### Slayt 1: Başlık (0:40)

Good morning. After a mine accident, like Soma in 2014 or Amasra in 2022, rescue teams have to go into tunnels without knowing what is
left of them or where the trapped miners are. Our project is a robot that goes in first. It enters a mine with no map and no GPS,
explores it, finds the victims, and comes back with a map that shows where they are. Everything you will see is in simulation, with ROS
Noetic, Gazebo and a Clearpath Husky.

### Slayt 2: Beş görev (0:55)

The robot has five jobs, and it has to do all of them on its own. First, it has to know where it is, without GPS, using its wheels, an
IMU and a LiDAR. Second, it has to decide where to go next, because nobody drives it. Third, it has to avoid debris and also the people
it is looking for. Fourth, it has to find the victims in the dark, with its own light. And fifth, it has to come back to the entrance.
We measured it by victims found, position error, mission time and contacts, and after the final runs also by the quality of the map,
the error along the path and how fast the camera covered the floor.

### Slayt 3: Robotun taşıdıkları (1:00)

The robot carries four kinds of sensors. The main LiDAR sits 0.44 metres above the floor and sees 270 degrees; we set its noise to the
12 millimetres of the real sensor's data sheet. Below it, on the bumper, is a second, low laser at 0.17 metres. We added it after the
robot drove onto the legs of a sitting person, because legs are below the main LiDAR. Then a camera with a spot light, since the mine is
dark, and finally an IMU and wheel encoders. On the right you see a victim as the robot's camera saw it. Each victim sits next to a box
with AprilTags on all four sides. A tag gives the position of the box and a number, so the robot never counts the same person twice.

### Slayt 4: Hazır parçalar ve bizimkiler (0:45)

We did not rewrite the standard parts. gmapping builds the map and corrects the position; this is SLAM with a particle filter.
robot_localization fuses wheels and IMU with an extended Kalman filter. move_base plans the path and drives, and apriltag_ros reads the
tags. Our own work is in three nodes. The explorer decides where to look next. The mission manager runs the mission: explore, return,
report, and it gets the robot unstuck. And the victim localizer turns tag sightings into positions on the map, where close views count
more than distant ones.

### Slayt 5: ROS node grafiği (1:00)

This is how the parts talk to each other in one mission. Grey boxes are ours, white boxes are ROS packages, and Gazebo is drawn twice:
the sensors at the top, the wheels at the bottom. From Gazebo, the EKF gets wheel odometry and the IMU, gmapping gets the laser scan,
and apriltag_ros gets the camera image. gmapping's map goes to move_base and to the mission manager. apriltag_ros sends its detections
to our victim localizer, which publishes the victims. The mission manager, which also contains our explorer, sends goals to move_base.
move_base's velocity command and the manager's own back-up command go through twist_mux, which picks one, to the wheels. One command,
mission.launch, starts all of this.
[kısaltılabilir: Not drawn are the coordinate transforms, and the true pose from Gazebo, which only our evaluation reads, never the robot.]

*Geçiş:* Now [2. konuşmacının adı] will explain how the robot decides where to go.

---

## 2. konuşmacı: slayt 6–9 (~3:50)

### Slayt 6: Kamera için planlamak (1:25)

This is the main idea of the project. The usual way to explore is to drive to the border between known and unknown space on the
LiDAR map. But the LiDAR maps fifteen metres around the robot, while the camera looks only ahead and reads tags reliably up to about
seven metres. So a map can look finished while the camera has never seen parts of the floor, and someone can be sitting there. Our
explorer therefore scores each possible goal by how much new floor the camera would see from there, weighed against the length of the
path to it. This criterion comes from González-Baños and Latombe; the difference is that we count what the camera sees. Before going
home, the robot also looks at every wall the camera has missed, because victims sit against walls. The result, on the same mine and the
actual paths of eleven missions: with the ready-made explorer, explore_lite, 10.6 percent of the places along the walls never entered
the image. With ours, 0.2 percent. The price is time: about 1300 seconds per mission instead of 750.

### Slayt 7: Küçük geometrik ayrıntılar (0:50)

Most of our failures were not about planning. They came from small geometric details. First, legs below the LiDAR: the robot drove
onto sitting people, and the low laser fixed that. Second, old obstacles piled up: with odometry drift, old traces of legs were
smeared around the robot until it could not move, so it now backs up and then clears its costmaps. Third, backing up blind: nothing
looks behind the robot, so it now checks the SLAM map first and drives forward if there is no room behind. Every one of these rules
came from a run that went wrong and that we looked at in the logs.

### Slayt 8: Test dünyası (0:35)

We evaluated the robot in a piece of a cave world built from DARPA Subterranean Challenge models, 524 square metres, with one loop, four
junctions and dead ends. We closed the cut tunnels with rock falls and added rock piles. It is dark, so only the robot's light helps.
Five victims are placed at random along the walls, and a seed decides where. The map you see is the robot's own, from one mission.

### Slayt 9: Final değerlendirmesi (1:00)

For the final evaluation we froze the code and wrote down the pass criteria before running anything, so we could not choose them after
seeing the results. The criteria are ours; the course did not give any. We ran twenty missions on placements the robot had never seen,
with no intervention, and every started mission counts. All twenty missions came back to the entrance; we needed nineteen. All 100
victims were found, with no wrong or double reports. The mean position error was 0.11 metres, where we allowed 0.30. And no mission
touched a person. A mission took on average about 2000 seconds and 457 metres. But this was our second attempt.

*Geçiş:* [3. konuşmacının adı] will show all our KPIs, and what went wrong the first time.

---

## 3. konuşmacı: slayt 10–14 (~5:05, video dahil)

### Slayt 10: KPI tablosu (0:50)

Here are all our KPIs against their targets. The six with a target written before the final evaluation were all met. One rule was not
met: we had said our explorer may take at most 1.4 times as long as explore_lite, and it took 1.47 times. We did not move the
threshold after seeing the result; it stays a "no". For the measures without a target, we added values from the literature, but only
for orientation, because we found them afterwards and the setups differ. For example, in the DARPA Subterranean Challenge a victim
report counts if it is within five metres; ours are within about ten centimetres.

### Slayt 11: Harita, yol ve kapsama (1:00)

After the final evaluation we computed four more measures from the saved runs, without new simulations. The free space of the robot's
map matches the true floor to 95.7 percent. Along the whole path, the SLAM position is 13 centimetres from the truth, against almost
one metre for wheel odometry and IMU alone. The camera has seen 90 percent of the floor after fourteen minutes, and the last victim is
found after eight minutes on average. The rest of the mission goes to the last walls and the way back. And in twenty missions the robot
never touched a wall or a rock. To trust that number, we drove the robot into the walls five times on purpose: Gazebo logged five
contacts, and our measure found all five.

### Slayt 12: İlk deneme (0:45)

The first attempt failed in one mission, and we want to show it. The robot got stuck at a wall after 665 seconds. It cleared its
costmaps, so the wall behind it looked free. It backed up one metre, into that wall, and then the planner found no path from inside
the wall; it stayed there for 1732 seconds. We fixed this by checking the SLAM map, whose walls are never cleared, before backing up,
and ran the whole evaluation again on twenty new placements. So in forty missions, one failed, and the cause was a recovery move, not
the planner.

### Slayt 13: Sınırlar (0:45)

What the robot cannot do yet. Ramps: a 2D LiDAR takes a slope for a wall. The robot can climb fifteen degrees, but its map breaks from
five. Lasers at three heights told slope from wall, but in a smooth tunnel the position still slid by one to four metres, so the final
world has no ramps; this needs a 3D sensor. Driving backwards with a rear laser worked, but took 13 percent longer, so we did not use
it. And of course, tags make detection easy, and everything is simulation.

### Slayt 14: Video ve kapanış (0:25 + video 1:19)

To finish, here is one complete mission, 25 times faster. On the left is the map the robot builds, on the right its camera.

*[Video: `gorev_kisa_25x.mp4`, 79 s. Video bitince:]*

The robot found all five victims and came back. All code, settings and the logs of every run are in our repository. Thank you, we
are happy to take questions.
