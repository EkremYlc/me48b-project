# Final sunumu: konuşma metni

Sunum 15 dakika, üç kişi konuşuyor (hocanın 11 Aralık duyurusu: "15 minutes per team. All members present."). Canlı demo yok (K-043);
son slaytta kayıtlı video oynatılıyor. Slaytlar `slides.pptx` (15 slayt, `build_slides.js`).

## Süre planı

Konuşma hızı dakikada ~130 kelime alındı (tahmin; gerçek süre provada ölçülmeli). Toplam ~14 dakika; kalan ~1 dakika geçişler ve aksilik payı.

| Bölüm | Slaytlar | Konu | Kelime | Süre |
|---|---|---|---|---|
| 1. konuşmacı | 1–5 | Problem, robot, yazılım, ROS node grafiği | ~560 | ~4:20 |
| 2. konuşmacı | 6–10 | Kamera için keşif, hatalar, 52 deney ve altı problem, test dünyası, final değerlendirmesi | ~620 | ~4:50 |
| 3. konuşmacı | 11–15 | KPI'lar, harita ve kapsama, ilk deneme, sınırlar, video | ~480 + video 1:19 | ~5:05 |
| **Toplam** | | | ~1660 + video | **~14:15** |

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

## 2. konuşmacı: slayt 6–10 (~4:50)

### Slayt 6: Kamera için planlamak (1:25)

This is the main idea of the project. The usual way to explore is to drive to the border between known and unknown space on the
LiDAR map. But the LiDAR maps fifteen metres around the robot, while the camera looks only ahead and reads tags reliably up to about
seven metres. So a map can look finished while the camera has never seen parts of the floor, and someone can be sitting there. Our
explorer therefore scores each possible goal by how much new floor the camera would see from there, weighed against the length of the
path to it. This criterion comes from González-Baños and Latombe; the difference is that we count what the camera sees. Before going
home, the robot also looks at every wall the camera has missed, because victims sit against walls. The result, on the same mine and the
actual paths of eleven missions: with the ready-made explorer, explore_lite, 10.6 percent of the places along the walls never entered
the image. With ours, 0.2 percent, even before we added that wall check. The price is time: about 1300 seconds per mission instead of 750,
and about 2000 in the final version with the wall check.

### Slayt 7: Küçük geometrik ayrıntılar (0:50)

Most of our failures were not about planning. They came from small geometric details. First, legs below the LiDAR: the robot drove
onto sitting people, and a low laser made that rare. Second, old obstacles piled up: with odometry drift, old traces of legs were
smeared around the robot until it could not move, so it now backs up and then clears its costmaps. Third, backing up blind: nothing
looks behind the robot, so it now checks the SLAM map first and drives forward if there is no room behind. Every one of these rules
came from a run that went wrong and that we looked at in the logs.

### Slayt 8: 52 deney, altı problem (1:00)

How did we get here? Over the project we ran 52 experiments, about 380 simulation runs, and they fall into six problems. First,
seeing the tags in the dark: with the robot's own light it reads them at every angle up to seven metres. Second, the position of a
victim: with wheels and IMU alone the error grew to a metre; with the SLAM map, and by turning on the spot before driving straight, it
fell to eight centimetres. Third, finding the way: we fixed the wheel friction of the simulation and changed the global planner, and
the robot completed ten of ten runs. Fourth, exploring alone with explore_lite: the robot came home, but missed victims. That led to
the fifth problem and our own explorer, which plans for the camera. And sixth, the sloped floor, which a 2D LiDAR cannot handle, so the
final world has no ramps. Almost every step came from the result of the one before.

### Slayt 9: Test dünyası (0:35)

We evaluated the robot in a piece of a cave world built from DARPA Subterranean Challenge models, 524 square metres, with one loop, four
junctions and dead ends. We closed the cut tunnels with rock falls and added rock piles. It is dark, so only the robot's light helps.
Five victims are placed at random along the walls, and a seed decides where. The map you see is the robot's own, from one mission.

### Slayt 10: Final değerlendirmesi (1:00)

For the final evaluation we froze the code and wrote down the pass criteria before running anything, so we could not choose them after
seeing the results. The criteria are ours; the course did not give any. We ran twenty missions on placements the robot had never seen,
with no intervention, and every started mission counts. All twenty missions came back to the entrance; we needed nineteen. All 100
victims were found, with no wrong or double reports. The mean position error was 0.11 metres, where we allowed 0.30. And no mission
touched a person. A mission took on average about 2000 seconds and 457 metres. But this was our second attempt.

*Geçiş:* [3. konuşmacının adı] will show all our KPIs, and what went wrong the first time.

---

## 3. konuşmacı: slayt 11–15 (~5:05, video dahil)

### Slayt 11: KPI tablosu (0:50)

Here are all our KPIs against their targets. The six with a target written before the final evaluation were all met. One rule was not
met: we had said our explorer may take at most 1.4 times as long as explore_lite, and it took 1.47 times. We did not move the
threshold after seeing the result; it stays a "no". For the measures without a target, we added values from the literature, but only
for orientation, because we found them afterwards and the setups differ. For example, in the DARPA Subterranean Challenge a victim
report counts if it is within five metres; ours are within about ten centimetres.

### Slayt 12: Harita, yol ve kapsama (1:00)

After the final evaluation we computed four more measures from the saved runs, without new simulations. The free space of the robot's
map matches the true floor to 95.7 percent. Along the whole path, the SLAM position is 13 centimetres from the truth, against almost
one metre for wheel odometry and IMU alone. The camera has seen 90 percent of the floor after fourteen minutes, and the last victim is
found after eight minutes on average. The rest of the mission goes to the last walls and the way back. And in twenty missions the robot
never touched a wall or a rock. To trust that number, we drove the robot into the walls five times on purpose: Gazebo logged five
contacts, and our measure found all five.

### Slayt 13: İlk deneme (0:45)

The first attempt failed in one mission, and we want to show it. The robot got stuck at a wall after 665 seconds. It cleared its
costmaps, so the wall behind it looked free. It backed up one metre and stopped seven centimetres from the real wall. But on its own map that place
was inside the wall, so the planner found no path, and it stayed there for 1732 seconds. We fixed this by checking the SLAM map, whose walls are never cleared, before backing up,
and ran the whole evaluation again on twenty new placements. So in forty missions, one failed, and the cause was a recovery move, not
the planner.

### Slayt 14: Sınırlar (0:45)

What the robot cannot do yet. Ramps: a 2D LiDAR takes a slope for a wall. The robot can climb fifteen degrees, but its map breaks from
five. Lasers at three heights told slope from wall, but in a smooth tunnel the position still slid by one to four metres, so the final
world has no ramps; this needs a 3D sensor. Driving backwards with a rear laser worked, but took 13 percent longer, so we did not use
it. And of course, tags make detection easy, and everything is simulation.

### Slayt 15: Video ve kapanış (0:25 + video 1:19)

To finish, here is one complete mission, 25 times faster. On the left is the map the robot builds, on the right its camera.

*[Video: `gorev_kisa_25x.mp4`, 79 s. Video bitince:]*

The robot found all five victims and came back. All code, settings and the logs of every run are in our repository. Thank you, we
are happy to take questions.

---

## Hocanın sorabileceği sorular ve cevapları

Cevaplar İngilizce, söylenecek gibi yazıldı; parantez içindekiler kaynak (rapor bölümü, karar ya da deney numarası). TA'nın cevabına
göre yapay zekâ serbest ama "sisteminizin ne yaptığını ayrıntılı açıklıyor olmanız lazım": her konuşmacı kendi bölümü dışındaki
soruları da cevaplayabilmeli.

### Sistem ve yöntem seçimleri

**1. Why did you use AprilTags instead of detecting people?**
Our question was exploration and localization in a dark mine, not person detection. Tags turn detection into a problem with known
geometry: one detection gives the position of the box and an ID. A real system would need a person detector, for example on thermal
images; we list this as a limitation. (Rapor: Related Work, Discussion)

**2. How do you avoid counting the same victim twice?**
Each victim's box has four tags with its own numbers, 4N to 4N+3, and the four are one tag bundle in apriltag_ros. When the same bundle
is seen again, the robot updates that victim's position instead of adding a new one. We did not merge by distance, because that needs a
threshold and could join two people sitting close together. (docs/plan.md, kazazede_tespiti.md)

**3. How is a victim's position estimated?**
Every detection is transformed into the map frame at the time of the image, then all detections of a victim are averaged with weights
one over the variance. The variance grows with the fourth power of the distance, so close views dominate. (Rapor: Victim Detection;
Siegwart 5.6.3.1; victim_tracker.py)

**4. Why gmapping and not another SLAM package?**
gmapping is the 2D SLAM of the course, a Rao-Blackwellized particle filter. We use 5 cm cells and 30 particles, the defaults and the
lecture example. In the test tunnel it ended 41.6 m of driving with 3 cm position error, and in the mine the path error was 0.13 m, so we
did not need to switch. slam_toolbox was our backup. (K-027, Lecture 07, Tablo IV)

**5. What does the EKF fuse, and did you tune it?**
Wheel odometry and the IMU, through robot_localization. We kept Husky's own configuration and did not tune it. The EKF publishes
odom to base_link, gmapping publishes map to odom and corrects the drift. Alone, wheels plus IMU have a path error of almost one metre;
with SLAM the error is 13 cm. (TODO 4, Tablo IV)

**6. Why does a skid-steer robot need the IMU?**
A skid-steer robot turns by driving its wheels at different speeds, so the wheels must slip in every turn. Wheel odometry is therefore
poor for heading; the gyroscope measures rotation independently of the wheels. (Siegwart 2.3.2.3 and 4.1.4.2)

**7. How does the robot plan and drive?**
move_base: Dijkstra on the global costmap, and the dynamic window approach as the local planner, at up to 0.4 m/s and 0.6 rad/s. The
costmaps get both lasers; the inflation radius is 1 m, so paths stay away from the walls. (Rapor: Navigation, planners.yaml)

**8. Why is the low laser not used for the map?**
It sits 0.17 m above the floor and sees legs and small rocks. The map should show the walls; legs belong only in the costmaps, so the
robot keeps away from people without putting them into the map. (me48b_extras.urdf.xacro, K-031)

### Keşif

**9. Explain your exploration criterion.**
Every 0.4 m in the reachable free space we try viewing directions and take the pose with the highest g = A times e to the minus lambda
L, where A is the floor the camera sees for the first time and L the path length. Lambda is 0.15 per metre. This is the
criterion of González-Baños and Latombe; the difference is that A is measured for the camera, between 1.8 and 4.5 m and within its
60 degree field of view, not for the LiDAR. (Rapor: Choosing the Next Viewpoint)

**10. When does the robot decide that exploration is finished?**
When no goal has enough new floor left, less than 0.7 square metres plus 0.1 per metre of path. Then it checks the walls the camera has
not seen, until less than 0.3 m of unseen wall is visible from anywhere reachable. Then it drives back. A time limit of 2400 s also
sends it back. (Rapor: Checking the Walls, Mission Manager)

**11. Your explorer is slower than explore_lite. Is it worth it?**
It took 1.47 times as long, and we had set 1.4 as our limit, so we report that rule as not met. With the wall check, the final version
takes about 2.7 times as long as explore_lite in the mine, on other placements. But with explore_lite about one in ten
places along the walls never entered the camera image; with ours, 0.2 percent. For 100 victims that is roughly six to eleven missed
people. For a rescue robot we think a longer mission is the better trade, and lambda lets an operator trade time for coverage.
(Tablo II, Discussion)

**12. What if a victim is not next to a wall?**
The wall check is extra; the main criterion covers the floor. In the final runs the camera saw at least 97 percent of the floor in every
mission, 99.7 percent on average. (Final Evaluation, Tablo IV)

### Sonuçlar ve değerlendirme

**13. How do you know the results are not chosen after the fact?**
We wrote the pass criteria before the final runs, used only placements never used for tuning, counted every started mission and did
not intervene. We also report the first attempt, which failed, and the one rule we did not meet. All logs and settings are in the
repository. (K-037, Final Evaluation)

**14. Where does the "true" position come from?**
From Gazebo, through a ground-truth plugin. Only the evaluation reads it; no node of the robot does. The victim error is the horizontal
distance between the reported and the true position. (Şekil 1, evaluate_runs)

**15. Why did the first attempt fail, and how do you know the fix did not break something else?**
After clearing its costmaps the robot trusted a free-looking cell behind it and backed up to a place that its own map showed as wall, 7 cm
from the real one, so the planner found no path. Now it checks the SLAM map, whose
walls are never cleared, and drives forward when there is no room behind. We repeated two missions, then ran 20 new placements: all 20
came back. The same situation did not happen again, so we have not seen the fix resolve it. (Recovery, Final Evaluation)

**16. How did you measure contacts with walls?**
We placed the Husky's collision boxes on the true path and compared them with the collision mesh of the mine; 2 cm or less counts as
contact. To check the measure we drove into the walls five times on purpose: Gazebo logged five contacts and we found all five. It
counts events correctly but overestimates their length. (Procedure and Metrics, D-51, D-52)

**17. What is the IoU of the map?**
Intersection over union of the free cells in the robot's map and the true reachable floor: 95.7 percent, and 99.8 with 0.2 m tolerance.
95 percent of the wall cells lie within 9 cm of real rock. (Tablo IV)

### Sınırlar

**Ek. Did the robot ever touch a victim?**
Not in the 40 final missions, but four times it passed within one centimetre. In the last test before them it drove onto a leg in one of
eight missions. The low laser made this rare, but the front corners of the robot are outside its view. (Discussion, D-44, D-49)

**18. Why is there no ramp in the final world?**
A 2D LiDAR measures in one plane. When the robot tilts on a ramp, the plane hits the floor and the map shows a wall. The robot can
climb 15 degrees, but its map breaks from 5. Lasers at three heights removed the false walls, but in a smooth tunnel the position slid
by up to 4 m. Ramps need a 3D sensor. (Sloped Floor, K-035, K-039)

**19. What about long tunnels that look the same everywhere?**
That is the same weakness: a 2D LiDAR cannot tell where it is along a smooth straight tunnel. Our mine has junctions and rocks, which
give SLAM something to hold on to; a long smooth tunnel would need another sensor or slower driving. (Sloped Floor; docs/plan.md risks)

**20. What would change on a real robot?**
Person detection instead of tags, a real wheel model (we corrected the simulated wheel friction, and say so in the report), a 3D sensor
for ramps, and communication: underground there is no radio link, so a real robot might drop relays. We planned relays as an extension
but did not do them.

**21. How did you use AI tools?**
We used Claude Code to write and debug code, run experiments, search the literature and draft the report. We set the goals, made the
decisions, which are recorded in the repository, and checked the results. We can explain every part of the system. (Rapor: Contributions;
TA'nın cevabı)
