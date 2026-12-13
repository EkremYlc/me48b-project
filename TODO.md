# Yapılacaklar

Durum: ⬜ başlanmadı · 🔄 devam ediyor · ✅ bitti.
Bir işe başlayınca durumunu ve sorumlusunu güncelleyin. Proje ilerledikçe tablolara yeni satırlar eklenir.

## 1. Altyapı

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Google Cloud projesi ve takım üyelerini ekleme (Editor) | Yalın |
| ✅ | Bütçe uyarıları (25 / 45 USD) | Yalın |
| ✅ | Sanal makine `me48b-sim` (europe-west1-b, e2-standard-4, Ubuntu 20.04); bkz. `docs/vm.md` | Yusuf |
| ✅ | Kurulum script'i (`scripts/setup_vm.sh`): ROS Noetic, Gazebo ve tüm paketler tek komutla | Yusuf |
| ✅ | Kurulum script'ini yeniden çalıştırma (2026-12-12: Xvfb ve kişiye ayrı `ME48B_SIM_DISPLAY`, kamera için): Yusuf ✅, Kayra ✅ (2026-12-13, kamera ~8 Hz), Yalın ✅ (2026-12-13, kamera ~7 Hz) | Yalın |
| 🔄 | Uzak masaüstü (XFCE + Chrome Remote Desktop): Yusuf ve Kayra'da çalışıyor; Yalın `docs/vm.md` adımlarını yapacak | Yusuf |
| ✅ | GitHub deposu ve iskelet | Yusuf |
| ✅ | GitHub collaborator davetleri: Kayra ve Yalın kabul etti | Yusuf |

## 2. Ortam (maden dünyası)

| Durum | İş | Sorumlu |
|---|---|---|
| 🔄 | Aday dünyaları deneme (engcang maden modeli, LTU mağara dünyası): açılıyor mu, Husky sığıyor mu, akıcı mı? Maden elendi (engebeli zemin, 2D LiDAR yeri duvar görüyor); mağaranın girişi denendi, RTF ölçümü ve derin bölgeler kaldı (sonuçlar `docs/plan.md` bölüm 6) | Kayra |
| 🔄 | Seçilen dünya için indirme script'i: `scripts/download_worlds.sh` iki adayı da indiriyor (sürüm sabit, bütünlük kontrolü var); dünya seçilince sadeleştirilecek | Kayra |
| ⬜ | Kaza sonrası sahne: enkaz, kapalı geçitler | Kayra |
| ⬜ | Robot ışığı hazır olunca seçilen dünyayı karartmak (K-020) | Kayra |
| 🔄 | Kazazede modelleri (AprilTag'li) ve rastgele yerleşim: etiketli kutu modeli yazıldı (`victim_box_0`), Gazebo'da deneniyor; rastgele yerleşimde gerçek konumlar dosyaya yazılacak | Yalın |

## 3. Robot ve sensörler

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Husky'yi dünyada başlatan launch dosyası (`me48b_bringup`: sim, view, teleop; test tüneli) | Yusuf |
| 🔄 | Sensörler: 2D LiDAR, kamera, IMU hazır | Yusuf |
| ⬜ | Robot ışığı: karanlıkta 5 m'deki AprilTag okunabilmeli (Yusuf'tan Yalın'a geçti) | Yalın |
| ⬜ | Sensör gürültüsü ayarları | Yusuf |

## 4. Lokalizasyon ve haritalama

| Durum | İş | Sorumlu |
|---|---|---|
| ⬜ | EKF ile odometri + IMU birleştirme (robot_localization; şu an Husky'nin kendi ayarıyla çalışıyor) | Yusuf |
| ⬜ | SLAM (önce gmapping, gerekirse slam_toolbox) | Yusuf |
| ⬜ | Değerlendirme için gerçek konumu (ground truth) kaydetme | Yusuf |

## 5. Navigasyon ve keşif

| Durum | İş | Sorumlu |
|---|---|---|
| ⬜ | move_base ayarları (global planlayıcı, DWA) | |
| ⬜ | Frontier keşfi (explore_lite) | |

## 6. Kazazede tespiti

| Durum | İş | Sorumlu |
|---|---|---|
| 🔄 | AprilTag tespiti (apriltag_ros): launch ve ölçüm script'i yazıldı, sanal makinede denenecek; kararlar `docs/kazazede_tespiti.md` dosyasında | Yalın |
| ⬜ | Tespiti harita koordinatına çevirme (hedef frame parametre: önce `odom`, SLAM gelince `map`), aynı kazazedeyi tekrar saymama | Yalın |
| ⬜ | Kazazedeleri RViz'de işaretleme | Yalın |

## 7. Görev mantığı

| Durum | İş | Sorumlu |
|---|---|---|
| ⬜ | Durum makinesi: keşif → inceleme → raporlama → girişe dönüş | |
| ⬜ | Süre sınırı ve keşif bitti kararı | |

## 8. Değerlendirme

| Durum | İş | Sorumlu |
|---|---|---|
| ⬜ | Ölçütler: keşfedilen alan, bulunan kazazede, konum hatası, görev süresi, çarpışma | |
| ⬜ | Farklı kazazede yerleşimleriyle tekrarlı deneyler | |

## 9. Uzantılar (zaman kalırsa)

| Durum | İş | Sorumlu |
|---|---|---|
| ⬜ | İletişim kısıtı ve röle bırakma | |
| ⬜ | Kazazedeye yaklaşıp konumu iyileştirme | |

## 10. Teslimler

| Durum | İş | Tarih | Sorumlu |
|---|---|---|---|
| ✅ | Proje tanımı (Moodle template) | gönderildi | |
| ⬜ | Ara değerlendirme (progress review) | ? | |
| ⬜ | Video demo | ? | |
| ⬜ | IEEE formatında rapor | ? | |
| ⬜ | Final sunumu ve canlı demo | ? | |
