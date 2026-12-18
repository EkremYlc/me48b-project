# Proje planı: maden kazası sonrası arama robotu

Bu dosya projenin ne yapacağını, hangi yöntemlerin neden seçildiğini ve bilinen riskleri toplar.
İş listesi ve kimin ne yaptığı `TODO.md` dosyasındadır; makineye bağlanma `docs/vm.md` dosyasındadır;
alınan kararlar ve seçenekleri `docs/decisions.md` dosyasındadır.
`CLAUDE.md`'deki teorik bilgi kuralı gereği her gerekçenin yanında kaynağı yazılıdır.

Son güncelleme: 2026-12-13.

## 1. Problem

Soma (2014) ve Amasra (2022) gibi maden kazalarından sonra kurtarma ekipleri tünellerin son halini ve mahsur
kalanların yerini bilmeden içeri girdi. Yeraltında GPS yoktur, ortam karanlıktır ve göçükler eski haritayı geçersiz
kılar. Robot ekipten önce girip bu bilgiyi toplar.

## 2. Robotun görevi

1. Maden girişinden başlar; girişi harita orijini kabul eder.
2. Haritasız ve GPS'siz keşif yapar, SLAM ile harita çıkarır, enkazdan kaçar.
3. Kazazedeleri bulur ve haritaya işaretler. Aynı kazazede iki kez sayılmaz.
4. Keşif bitince ya da süre dolunca girişe döner.

**Çıktı:** kazazede konumları işaretlenmiş bir maden haritası.

## 3. Değerlendirme ölçütleri

- Keşfedilen alan
- Bulunan kazazede sayısı
- Kazazede konum hatası (tahmin edilen ile gerçek konum arasındaki mesafe)
- Görev süresi
- Çarpışma sayısı

Gazebo'nun gerçek konum bilgisi (ground truth) **sadece değerlendirme için** kaydedilir; robot bunu kullanmaz.
Deneyler farklı kazazede yerleşimleriyle tekrarlanır.

## 4. Yöntemler

| Konu | Seçim | Yedek / not |
|---|---|---|
| Robot | Clearpath Husky (simülasyon) | Tüneller dar çıkarsa Jackal |
| Sensörler | 2D LiDAR, kamera (+ robota ışık), IMU, tekerlek enkoderleri | |
| Lokalizasyon | `robot_localization` EKF: tekerlek odometrisi + IMU | Husky'nin kendi launch'ları zaten bir EKF başlatıyor; önce o incelenecek |
| SLAM | `gmapping` | Harita büyüyünce sorun çıkarsa `slam_toolbox` |
| Navigasyon | `move_base`: global planlayıcı + DWA | |
| Keşif | `explore_lite` (frontier tabanlı) | |
| Kazazede tespiti | Kazazedenin yanında dört yanı AprilTag'li kutu + `apriltag_ros` | Ayrıntılar: `docs/kazazede_tespiti.md`. İleride renk ya da YOLO |
| Görev mantığı | Kendi Python node'umuz: durum makinesi | |

### Gerekçeler ve kaynaklar

- **Neden Husky?** Gerçek yeraltı aramalarında kullanılmış bir platform: DARPA Subterranean Challenge'da
  Team CoSTAR'ın filosunda Husky robotları vardı. Kaynak: [NeBula, Team CoSTAR (arXiv 2103.11470)](https://arxiv.org/abs/2103.11470).
  Simülasyonu Noetic'te apt ile kuruluyor (`ros-noetic-husky-simulator`).
  TurtleBot3 elendi: LiDAR'ı (LDS-01) en fazla 3.5 m ölçüyor, tünel için kısa.
  Kaynak: [ROBOTIS TurtleBot3 e-Manual, Features](https://emanual.robotis.com/docs/en/platform/turtlebot3/features/).
- **Neden IMU önemli?** Husky skid-steer bir robot: dönmek için aynı yöne bakan tekerlekleri farklı hızlarda
  döndürür ve dönüşte tekerlekler zemin üzerinde kayar. Bu yüzden sadece tekerlek ölçümüyle konum hesaplamak
  (dead reckoning) çok hatalıdır. Kaynak: Siegwart, *Introduction to Autonomous Mobile Robots* (2. baskı),
  §2.3.2.3 "Tracked slip/skid locomotion", s. 42. Jiroskop ise yönelimi tekerleklerden bağımsız ölçer.
  Kaynak: aynı kitap, §4.1.4.2 "Gyroscopes", s. 99. İkisini birleştirmek için EKF: ders Lab 7 (KF/EKF) ve
  [robot_localization belgeleri](http://docs.ros.org/en/noetic/api/robot_localization/html/index.html).
- **Koordinat çerçeveleri:** `map → odom → base_link`. EKF `odom → base_link`'i, SLAM `map → odom`'u yayınlar.
  Kaynak: [REP 105](https://www.ros.org/reps/rep-0105.html).
- **SLAM, global ve lokal planlama:** dersin konuları. Syllabus (ME48B01): "2D SLAM in Gazebo: Gmapping",
  global planlama "Dijkstra, A*", lokal planlama "DWA, TEB".
- **Keşif:** `explore_lite`, haritada bilinen ile bilinmeyen alanın sınırındaki (frontier) noktalara gider.
  Kaynak: [wiki.ros.org/explore_lite](http://wiki.ros.org/explore_lite).
- **Kazazede tespiti:** aynı yığını (Noetic, explore_lite, apriltag_ros, kazazede yerine AprilTag) kullanan bir
  çalışma var. Kaynak: [arXiv 2404.13767](https://arxiv.org/html/2404.13767v1), kodu
  [rzhao5659/MRProject](https://github.com/rzhao5659/MRProject).
- **Aynı kazazedeyi iki kez saymama:** her kazazedenin kutusunda kendine ait dört etiket numarası var (kazazede N:
  4N–4N+3) ve dördü `apriltag_ros`'ta tek grup ("tag bundle") olarak tanımlı. Aynı grup yeniden görülünce yeni
  kazazede eklenmez, konumu güncellenir. Mesafe eşiğiyle birleştirme seçilmedi: eşik ayarı ister ve birbirine yakın
  iki kazazedeyi tek sayabilir. Dört yüzün numaraları farklı, çünkü `apriltag_ros` bir görüntüde iki kez gördüğü
  numarayı siler. Kaynak:
  [common_functions.cpp](https://github.com/AprilRobotics/apriltag_ros/blob/master/apriltag_ros/src/common_functions.cpp).

### Kendi yazacağımız node'lar

- Görev durum makinesi: EXPLORE → INSPECT → REPORT → RETURN_HOME; süre sınırı ve "keşif bitti" kararı
- Kazazede konumlandırıcı: tespiti harita koordinatına çevirir, aynı kazazedeyi tekrar saymaz
- Keşif ve kapsama takibi (değerlendirme ölçütleri için)
- (Opsiyonel) röle yöneticisi

## 5. Riskler

- **Uzun düz tünelde LiDAR dejenerasyonu:** her yeri birbirine benzeyen bir tünelde LiDAR, robotun tünel boyunca
  nerede olduğunu ayırt edemez. Önlem: bu bölümlerde hızı düşürmek ve ayrıca raporlamak.
  Kaynak: [W. Zhen, S. Scherer, "Estimating the Localizability in Tunnel-like Environments using LiDAR and UWB",
  CMU](https://www.ri.cmu.edu/app/uploads/2019/06/root.pdf), Giriş bölümü.
- **2D LiDAR eğimli zeminde:** 2D LiDAR tek bir düzlemde ölçer (Siegwart §4.1.6, s. 108). Robot rampada eğilince
  bu düzlem tabana ya da tavana çarpabilir ve harita bunları duvar sanabilir. Önlem: düz bölgeler; deneyle
  kontrol edilecek.
- **GPU yok:** sanal makinede Gazebo penceresi işlemcinin yarısını kullanıyor ve 3 FPS civarında kalıyor
  (2026-12-02 ölçümü, `docs/vm.md`). Gazebo varsayılan olarak penceresiz çalışır, görselleştirme RViz'de yapılır.

## 6. Ortam

Seçildi: LTU mağara modelinden 524 m²'lik bir parça, göçük ve kaya yığınlarıyla (`mine_dark.world`, K-033). Aşağıdaki liste seçimden önceki adaylardır.


Adaylar (kontrol: Noetic'te açılıyor mu, Husky tünellere sığıyor mu, penceresiz modda akıcı mı?):
- [engcang/gazebo_maps](https://github.com/engcang/gazebo_maps) içindeki `large_mine_abandoned`
  (`GAZEBO_MODEL_PATH` ayarı gerekiyor)
- [LTU-RAI/gazebo_cave_world](https://github.com/LTU-RAI/gazebo_cave_world): DARPA SubT parçalarından yapılmış
  mağara dünyası

İkisi de olmazsa basit bloklardan kendi tünelimizi kurarız. Kaza sahnesi için eklenecekler: kaya yığınları,
kapalı geçitler, rastgele yerleşimli AprilTag'li kazazedeler. Nesneler `.world` dosyasında koordinatla
yerleştirilir; gerekirse model (mesh) Blender'da hazırlanıp `.dae` olarak verilir.

### Deneme sonuçları (Kayra, 2026-12-13, `me48b-sim`, Gazebo penceresiz)

Dünya dosyaları `me48b_worlds/worlds/` altında, modeller `scripts/download_worlds.sh` ile indirilir (Git'e girmez).

| | Test tüneli (karşılaştırma) | Maden (`mine.world`) | Mağara (`cave.world`) |
|---|---|---|---|
| Açılış süresi | – | 19 sn | 8–21 sn |
| RTF (ort. / en düşük) | 0.98 | 0.79 / 0.66 | ölçülecek (ilk ölçüm 0.58, başka bir simülasyonla çakıştığı için geçersiz) |
| Makine yükü | 2.5 / 4 çekirdek | – | ölçülecek |
| Zemin | düz | engebeli: eğim medyanı ~9°, en fazla 31° | girişte düz |
| 2D LiDAR | – | eğik ölçümlerin 2/3'ünde yeri duvar görüyor | girişte 6 m içinde yan duvar yok (geniş) |

- **Maden:** gerçek bir taramadan geldiği için zemin engebeli; Husky ve 2D LiDAR için uygun görünmüyor, aday
  olmaktan çıkarıldı. Asıl dosyadaki drone eklentisi ve eksik modeller çıkarıldı, gölgeler kapalı.
- **Mağara:** açılıyor ve giriş bölgesi düz; girişe robotun dışarı çıkmaması için duvar eklendi. Kalanlar: tek başına
  RTF ölçümü, derin bölgeler (dikey bacalar, eğimler), aydınlatma (K-020: hedef karanlık ortam).
- **Not:** Husky URDF'inde `front_laser` 180° ters takılı. TF kullanan paketleri etkilemez, ham açıyla çalışan kodu
  etkiler.

## 7. Uzantılar (zaman kalırsa)

- Simüle iletişim kısıtı ve röle bırakma (DARPA SubT'deki gibi)
- Kazazedeye yaklaşıp konum tahminini iyileştirme

## 8. Faydalı kaynaklar

- [HemanthJoseph/urban_search_and_rescue](https://github.com/HemanthJoseph/urban_search_and_rescue)
- Team CERBERUS, DARPA SubT: [arXiv 2207.04914](https://arxiv.org/pdf/2207.04914)
- SubT mağara dünyası: [arXiv 2004.08452](https://arxiv.org/pdf/2004.08452)
- Husky ve Jackal Noetic simülasyon belgeleri: <https://www.clearpathrobotics.com/assets/guides/noetic/>

## 9. Son hafta planı (teslim: 21 Aralık 2026)

Yazıldı: 2026-12-14. İşlerin hepsini Yalın yürütüyor; Yusuf ve Kayra istedikleri işi `TODO.md`'de adlarını yazarak alabilir.
Teslim edilecekler (ders programı ME48B01, "Term Project"): ROS/Gazebo kodu, video demo, IEEE formatında rapor; 14. haftada sunum,
canlı simülasyon ve kod incelemesi.

| Gün | Kod ve deney | Rapor, video, sunum | Gün sonunda elde ne olmalı? |
|---|---|---|---|
| 14 Pzt | Keşif programı seçimi, bacaklardan uzak durma, eğim deneyi, mağara dünyasının hızı | | Hangi keşif programı, kaç derece eğim: belli |
| 15 Sal | Son dünya: kavşaklı, çıkmaz kollu maden; kaya yığını, kapalı geçit, hafif eğim. Görev akışına inceleme ve raporlama | Rapor iskeleti, kaynak listesi | Robot yeni dünyada bir kez baştan sona görev yapar |
| 16 Çar | Yeni dünyada çok tur; çıkan hataların düzeltilmesi; sensör gürültüsü | Rapor: giriş, yöntem | Ölçütleri hesaplayan tek script |
| 17 Per | Düzeltmeler; **akşam kod dondurulur** | Rapor: deney düzeni, şekiller | `main`'de çalışan son sürüm |
| 18 Cum | Son değerlendirme: son dünyada en az 20 yeni yerleşim, iki makinede | Video için görüntü kaydı | Raporun sonuç tablosu |
| 19 Cmt | Yalnız hata düzeltme | Rapor biter; video kurgusu | Okunmaya hazır rapor |
| 20 Paz | Temiz bir makinede baştan kurulum denemesi | Sunum, canlı demo provası, kod anlatımı | Her şey teslime hazır |
| 21 Pzt | Yedek gün | Teslim | |

**Zaman yetmezse sırayla bırakılacaklar:** röle / iletişim kısıtı, kazazedeye yaklaşıp konumu iyileştirme, büyük eğimler, mağara dünyası (kendi
madenimiz yeterli). **Bırakılmayacaklar:** keşif, harita, kazazede bulma, eve dönüş, sonuç tablosu, rapor, video.

## Ek: Moodle'a gönderilen proje tanımı

**1. Project Title:** Autonomous Search Robot for Underground Mines after Accidents

**2. Full Task Description:**
After mine accidents such as Soma (2014) and Amasra (2022), rescue teams had to enter damaged mines without
knowing the current state of the tunnels or where trapped miners were. Our robot is meant to go in first: it
explores the mine with no prior map and no GPS, builds a map, finds victims, and reports their locations to the
rescue team.

The robot starts at the mine entrance. It explores the tunnels autonomously while mapping and localizing itself,
and avoids obstacles such as debris. While exploring it looks for victims with its onboard sensors. Detected
victims are marked on the map. When exploration is complete or a time limit is reached, the robot returns to the
entrance. The expected outcome is a map of the mine with the victim locations marked on it.

Success will be evaluated with metrics such as explored area, number of victims found, accuracy of the reported
victim locations, and mission time. Possible extensions include simulated communication limits (for example,
dropping relay nodes) and inspecting victims more closely to improve their location estimates.

**3. Environment Description:**
The project is fully simulated in Gazebo with ROS Noetic. The environment is an underground mine or tunnel
network built from open-source models, with narrow tunnels, junctions and dead ends. To represent a post-accident
scene we add obstacles such as rock piles and blocked passages. Victims are placed at different locations in the
mine. The environment is dark and GPS-denied, and the floor is mostly flat with some uneven areas.

**4. Robot Description:**
A rugged four-wheeled skid-steer ground robot in simulation: Clearpath Husky, a platform used in underground
search missions such as the DARPA Subterranean Challenge. A smaller platform such as Jackal may be used if the
tunnels turn out to be too narrow. Sensors: 2D LiDAR, camera, IMU and wheel encoders. Actuators: drive motors and
an onboard light for the camera. We plan to use ROS Noetic packages for the Husky simulation, SLAM, navigation,
frontier-based exploration and visual marker or object detection, together with our own nodes for mission logic
and victim localization.
