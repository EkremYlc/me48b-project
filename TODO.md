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
| ✅ | Uzak masaüstünde ekran koruyucuyu kapatma: herkes için animasyon kapalı (2026-12-13, K-028); açık oturumlar bir sonraki uzak masaüstü oturumunda alır | Yusuf |
| ✅ | Claude'un bulut oturumu için servis hesabı (`claude-agent`, K-038): hesap, güvenlik duvarı ve OS Login ayarı (Yusuf); üç IAM rolü (Yalın); anahtar ortam ayarında. 2026-12-14: bulut oturumundan IAP ile SSH ve `kim-var` çalıştı | Yusuf, Yalın |
| ✅ | GitHub collaborator davetleri: Kayra ve Yalın kabul etti | Yusuf |

## 2. Ortam (maden dünyası)

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Final dünyası: LTU mağara modelinden 524 m²'lik parça, göçükler ve kaya yığınlarıyla (`mine_dark.world`, K-033); ilk turlarda 5/5 kazazede | Yalın (Kayra'dan devralındı) |
| ✅ | İndirme script'i gerekmedi: final dünyası 0.3 MB, depoda duruyor (`make_mine.py` üretir); `download_worlds.sh` diğer dünyalar için kalıyor | Yalın (Kayra'dan devralındı) |
| ✅ | Eğimli zemin: robot 15°'ye çıkıyor ama 2D LiDAR 5°'yi bile duvar görüyor; final dünyasında rampa yok (D-40, K-035) | Yalın |
| 🔄 | Kaza sonrası sahne: göçükle kapalı geçitler ve kaya yığınları ✅; yer yer bozuk zemin deneniyor (`mine_uneven_dark.world`, D-42) | Yalın (Kayra'dan devralındı) |
| ✅ | Kazazede modelleri (AprilTag'li) ve rastgele yerleşim; madende 5 kişi, duvar dibinde, her seferinde farklı yerde (`place_victims`) | Yalın |

## 3. Robot ve sensörler

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Husky'yi dünyada başlatan launch dosyası (`me48b_bringup`: sim, view, teleop; test tüneli) | Yusuf |
| ✅ | Sensörler: 2D LiDAR, kamera, IMU hazır (ışık ayrı satırda, Yalın) | Yusuf |
| ✅ | Robot ışığı: karanlıkta 5 m'deki AprilTag her açıda okunuyor (D-07); simülasyonu belirgin yavaşlatmıyor (D-08) | Yalın |
| 🔄 | Sensör gürültüsü: ana lazer veri sayfasındaki 12 mm (K-036), diğerlerinde vardı; etkisi deneniyor (D-44) | Yalın (Yusuf'tan devralındı) |

## 4. Lokalizasyon ve haritalama

| Durum | İş | Sorumlu |
|---|---|---|
| ⬜ | EKF ile odometri + IMU birleştirme (robot_localization; şu an Husky'nin kendi ayarıyla çalışıyor). Kazazede turlarında EKF 1-2 m kayıyor, sanal makinede de (D-14); düz sürüşte kaymıyor, kıvrılarak sürüşte kayıyor; önce dönüp sonra düz gidince hata %42 azalıyor (D-15); kalanı araştırılacak | Yusuf |
| 🔄 | SLAM (önce gmapping, gerekirse slam_toolbox): test tünelinde çalışıyor, 41.6 m'de son konum hatası 3 cm (K-027); maden dünyasında denenecek | Yusuf |
| ✅ | Değerlendirme için gerçek konumu (ground truth) kaydetme: `roslaunch me48b_navigation ground_truth.launch` | Yusuf |

## 5. Navigasyon ve keşif

| Durum | İş | Sorumlu |
|---|---|---|
| 🔄 | move_base ayarları (global planlayıcı, DWA; ilerlerken dönüşü sınırlamak SLAM hatasını ciddi azaltıyor, D-15) | Yalın |
| 🔄 | Frontier keşfi: kendi programımız 29/30, hazır program 26/30 kazazede, ama bizimki 1.47 kat yavaş (sınır 1.4; D-38, D-39). Madende son karşılaştırma sürüyor (D-41, K-032) | Yalın |

## 6. Kazazede tespiti

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | AprilTag tespiti (apriltag_ros): karanlıkta 5 m'den her açıda okuyor, sanal makinede de doğrulandı (`docs/experiments` D-07); kararlar `docs/kazazede_tespiti.md` dosyasında | Yalın |
| 🔄 | Tespiti harita koordinatına çevirme, aynı kazazedeyi tekrar saymama: SLAM haritasında (`target_frame:=map`) çalışıyor, 9/9 bulundu, sanal makinede ortalama hata 0.31 m, en büyük 0.81 m (D-14); dönüp sonra düz giden sürüşle 0.08 m (Mac, D-15); maden dünyasında denenecek | Yalın |
| 🔄 | Yanda kalan kazazedeler: dönüşte de aranınca test tünelinde 9/9 bulundu (D-12, K-029); durup dönme ve maden dünyası denenecek | Yalın |
| ✅ | Kazazedeleri RViz'de işaretleme: `/victims` RViz ayarında ekli, görüntüde kontrol edildi (D-09) | Yalın |

## 7. Görev mantığı

| Durum | İş | Sorumlu |
|---|---|---|
| 🔄 | Durum makinesi: keşif, girişe dönüş, sonunda rapor (harita + konumlar) çalışıyor; `roslaunch me48b_mission mission.launch` her şeyi başlatır. İlk tam görevde 5/5 kazazede ve dönüş (D-43). İnceleme (yaklaşıp bakma) isteğe bağlı | Yalın |
| 🔄 | Süre sınırı ve keşif bitti kararı (`mission_manager` içinde çalışıyor) | Yalın |

## 8. Değerlendirme

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Ölçütler: alan, kazazede, konum hatası, süre, yol, takılma, dokunma: `rosrun me48b_mission evaluate_runs KLASÖR --world mine` | Yalın |
| 🔄 | Farklı kazazede yerleşimleriyle tekrarlı deneyler: test tünelinde 10 yerleşim, 30/30 bulundu, ortalama hata 0.09 m (D-16); navigasyon ve maden dünyası gelince tekrarlanacak | Yalın |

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
| ✅ | Video demo: yerleşim 124, 1967 s, 5/5, eve döndü; kısa (25x, 79 s) ve uzun (33 dk) mp4, kareler ve görev raporu Yalın'ın bilgisayarında `me48B/video/` (Git'te değil) | 20 Aralık | Yalın |
| 🔄 | IEEE formatında rapor (`report/main.tex`): bütün bölümler yazıldı (final sınavı D-45/D-48, rampa, geri sürüş); "Contributions" paragrafını takım okuyup onaylayacak | 19 Aralık | Yalın |
| 🔄 | Final sunumu ve canlı demo: slaytlar hazır (`presentation/slides.pptx`, notlarıyla); canlı demo nerede çalışacak, TA'ya sorulacak | 21 Aralık | Takım |
| ⬜ | Videoyu takımın Drive klasörüne yüklemek | 20 Aralık | Yalın |
| ✅ | Final sınavı (K-037): ilk deneme D-45 geçemedi (99/100); ikinci deneme D-48 geçti (20/20, 100/100, 0.106 m) | 15 Aralık | Yalın |
