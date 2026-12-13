# Kazazede tespiti: belirlememiz gerekenler

Taslak. Yöntem belli (AprilTag + `apriltag_ros`, bkz. `docs/plan.md` bölüm 4); aşağıdakiler henüz kararlaştırılmadı.
Her maddeyi konuştukça **Karar** satırını dolduracağız. Teorik gerekçelerin yanına kaynağı yazılacak.

## 1. Etiket ailesi, boyutu ve yeri

- Hangi AprilTag ailesi kullanılacak?
- Etiketin kenar uzunluğu kaç cm olacak?
- Etiket modelin neresine konacak, kaç yüzünde olacak?

**Karar:** Kazazedenin yanında dört yan yüzü etiketli bir kutu (2026-12-13). Başlangıç etiket boyutu 20 cm; 5 m'den
okunmazsa büyütülecek. Aile: `tag36h11`; 5 m'den okuma yetersiz kalırsa `tagStandard41h12` denenecek.

- Gerekçe: robotun kazazedeye hangi yönden yaklaşacağı bilinmiyor; kutu her yönden görülebilir.
- Kutunun dört yüzünde **farklı** numaralar olacak (ör. kazazede 0: 0–3, kazazede 1: 4–7). `apriltag_ros` varsayılan
  ayarda (`remove_duplicates`) aynı numarayı bir görüntüde iki kez görürse ikisini de siler; kutuya köşeden bakınca bu
  olurdu. Kaynak: [common_functions.cpp](https://github.com/AprilRobotics/apriltag_ros/blob/master/apriltag_ros/src/common_functions.cpp).
- Dört etiket `tags.yaml` içinde tek bir "tag bundle" olarak tanımlanacak, konumları kutu merkezine göre yazılacak.
  Kaynak: [tags.yaml](https://github.com/AprilRobotics/apriltag_ros/blob/master/apriltag_ros/config/tags.yaml).

## 2. Okuma mesafesi ve açısı

- Etiket en fazla kaç metreden ve hangi açıya kadar okunabiliyor?
- Bunu test tünelinde nasıl ölçeceğiz?
- Bilinen: kamera 640x480, 10 FPS ayarlı (sanal makinede ~7–8 Hz ölçüldü), hafif aşağı bakıyor.

**Karar:** Etiket 5 m'den fark edilebilmeli (2026-12-13). Test tünelinde doğrulanacak; açı sınırı henüz açık.

- Gerekçe: uzaktan okunabilen etiket yakından da okunur, robotun kazazedeyi kaçırma riski azalır.
- 20 cm etiket 5 m'de, dik bakışta yaklaşık 22 piksel genişliğinde görünür (640 px genişlik, 60° yatay görüş açısı).
  Formül: [gazebo_ros_camera_utils.cpp](https://github.com/ros-simulation/gazebo_ros_pkgs/blob/noetic-devel/gazebo_plugins/src/gazebo_ros_camera_utils.cpp).

**Gazebo ölçümü (2026-12-13, aydınlık test tüneli, konum başına 20 görüntü):**

| Mesafe | 0° | 20° | 45° | Ortalama konum hatası |
|---|---|---|---|---|
| 2 m | 20/20 | 20/20 | 20/20 | 2-4 mm |
| 3 m | 20/20 | 20/20 | 20/20 | 4-5 mm |
| 4 m | 20/20 | 0/20 | 0/20 | 17 mm (sadece 0°) |
| 5-10 m | 0/20 | 0/20 | 0/20 | - |

- **5 m hedefi bu ışıkta tutmadı.** Sebep etiketin boyutu değil, ışık: güneş kutunun arkasından geliyor, robota bakan yüz
  gölgede. Etiketin beyazı ~41/255, yanındaki zemin çok daha parlak.
- Aynı görüntülerin parlaklığı 4 katına çıkarılınca (bilgisayarda, AprilTag kütüphanesiyle) 5 m ve 7 m'de bütün açılarda
  okundu; 3 katı yetmedi. Robotun kendi ışığı etikete önden vuracağı için durumu düzeltmesi beklenir (tahmin).
- Kameranın arkasında çıkan ölçüm (bölüm 4) bu denemede hiç görülmedi.

## 3. Aynı kazazedeyi tekrar saymama

- Her kazazedeye ayrı etiket numarası mı verilecek (en basit seçenek), yoksa konum yakınlığına mı bakılacak?

**Karar:** Her etiket grubu (kutu) tek bir kazazede (2026-12-13). Aynı grup yeniden görülünce yeni kazazede eklenmez,
konumu güncellenir.

## 4. Birden fazla ölçümü tek konuma indirgeme

- Aynı kazazede birçok karede görülünce konum nasıl hesaplanacak (ör. ortalama, medyan)?
- Bir tespiti geçerli saymak için en az kaç ölçüm gerekecek?

**Karar:** Ağırlıklı ortalama (2026-12-13). Aşağıdaki sayılar başlangıç değeri, test tünelinde ayarlanacak.

- Her tespit robotun o anki konumuyla `map` koordinatına çevrilir, sonra ağırlığı `1/σ²` ile ortalamaya katılır.
  Kaynak: Siegwart, *Introduction to Autonomous Mobile Robots*, §5.6.3.1, s. 229-230, denklem 5.33-5.34.
- Ölçüm varyansı mesafenin 4. kuvvetiyle büyütülür. Kaynak: [arXiv 2404.13767](https://arxiv.org/html/2404.13767v1), Bölüm IV-C.
- Mevcut tahminden 1 m'den uzağa düşen ölçüm ortalamaya katılmaz (bizim başlangıç önerimiz).
- En az 5 ölçüm birikmeden kazazede raporlanmaz (bizim başlangıç önerimiz).
- Sınır: bu yöntem SLAM'den gelen konum hatasını düzeltmez.
- Kameranın arkasında çıkan ölçüm (kamera çerçevesinde z ≤ 0) hemen atılır. Gazebo dışında hesaplanan ideal görüntülerde
  (2026-12-13) 1920 ölçümün 32'si 12-16 m saptı; hepsinde kutu kameranın arkasında görünüyordu. Hepsi iki yüz birden
  görünürken çıktı (6 m/45°, 7 m/40°, 8 m/50°) ve bu konumlarda ölçümlerin yaklaşık dörtte biriydi.
- İlk tahmin yine de tek ölçüme dayanmasın: ilk 5 geçerli ölçümün medyanı alınır (öneri).
- Kod: `me48b_mission/scripts/victim_localizer` (ROS) ve `victim_tracker.py` (hesap). Başlamak için birbirine yakın en az 5
  ölçüm ve bunların çoğunlukta olması gerekir. Tahmin baştan yanlışsa ve 5 yeni ölçüm başka bir yerde birleşirse,
  kazazede o yerden yeniden başlar.
- Deneme (2026-12-13, Gazebo'suz, gerçek `apriltag_ros`, hareket eden sahte kamera, aydınlık, robot konumu kusursuz):
  90 ölçümden sonra konum hatası 2 mm. Gazebo'da, karanlıkta ve gerçek odometriyle henüz denenmedi.

## 5. Karanlıkta tespit

- Robot ışığı tespit için yeterli olacak mı?
- Işık henüz eklenmedi. O zamana kadar aydınlık test tünelinde mi çalışacağız?

**Karar:** Ortam karanlık olacak (takım kararı, 2026-12-13). Tespit karanlıkta, robotun kendi ışığıyla çalışmalı.

- Aydınlık test tüneli sadece ilk kurulum ve hata ayıklama için. 5 m hedefi asıl karanlıkta doğrulanacak.
- Robot ışığı 5 m ötedeki etiketi okunacak kadar aydınlatmalı (ışığı Yalın ekleyecek).
- Karanlıkta 5 m'den okunmazsa önce ışığın gücü ve açısı ayarlanacak, sonra gerekirse etiket büyütülecek.
