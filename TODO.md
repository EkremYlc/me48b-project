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
| 🔄 | Claude'un bulut oturumu için servis hesabı (`claude-agent`, K-034): hesap, güvenlik duvarı ve OS Login ayarı tamam (Yusuf); üç IAM rolünü proje sahibi verecek (Yalın); anahtar ortam ayarına eklenecek (Yusuf) | Yusuf, Yalın |
| ✅ | GitHub collaborator davetleri: Kayra ve Yalın kabul etti | Yusuf |

## 2. Ortam (maden dünyası)

| Durum | İş | Sorumlu |
|---|---|---|
| 🔄 | Dünyayı seçme ve hazırlama: engcang madeni elendi (engebeli, 2D LiDAR yeri duvar görüyor); LTU mağarasının hızı ölçülecek; olmazsa kendi madenimiz (Sal 15) | Yalın (Kayra'dan devralındı) |
| 🔄 | Seçilen dünya için indirme script'i: `scripts/download_worlds.sh` hazır (`kayra/mine-world`), dünya seçilince sadeleşecek | Yalın (Kayra'dan devralındı) |
| ⬜ | Kaza sonrası sahne: enkaz, kapalı geçitler, hafif eğim (Sal 15) | Yalın (Kayra'dan devralındı) |
| 🔄 | Kazazede modelleri (AprilTag'li) ve rastgele yerleşim: `place_victims` oturan insan, sandık ve kutuyu yerleştiriyor; maden dünyası için alan dosyası eksik (dünya seçilince) | Yalın |

## 3. Robot ve sensörler

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Husky'yi dünyada başlatan launch dosyası (`me48b_bringup`: sim, view, teleop; test tüneli) | Yusuf |
| ✅ | Sensörler: 2D LiDAR, kamera, IMU hazır (ışık ayrı satırda, Yalın) | Yusuf |
| ✅ | Robot ışığı: karanlıkta 5 m'deki AprilTag her açıda okunuyor (D-07); simülasyonu belirgin yavaşlatmıyor (D-08) | Yalın |
| ⬜ | Sensör gürültüsü ayarları (Çar 16) | Yalın (Yusuf'tan devralındı) |

## 4. Lokalizasyon ve haritalama

| Durum | İş | Sorumlu |
|---|---|---|
| ⬜ | EKF ile odometri + IMU birleştirme (robot_localization; şu an Husky'nin kendi ayarıyla çalışıyor). Kazazede turlarında EKF 1-2 m kayıyor, sanal makinede de (D-14); düz sürüşte kaymıyor, kıvrılarak sürüşte kayıyor; önce dönüp sonra düz gidince hata %42 azalıyor (D-15); kalanı araştırılacak | Yusuf |
| 🔄 | SLAM (önce gmapping, gerekirse slam_toolbox): test tünelinde çalışıyor, 41.6 m'de son konum hatası 3 cm (K-027); maden dünyasında denenecek | Yusuf |
| ✅ | Değerlendirme için gerçek konumu (ground truth) kaydetme: `roslaunch me48b_navigation ground_truth.launch` | Yusuf |

## 5. Navigasyon ve keşif

| Durum | İş | Sorumlu |
|---|---|---|
| 🔄 | move_base ayarları (global planlayıcı, DWA; ilerlerken dönüşü sınırlamak SLAM hatasını ciddi azaltıyor, D-15); `yalin/navigation` dalında | Yalın |
| 🔄 | Frontier keşfi: `explore_lite` ile kendi yazdığımız program karşılaştırılıyor, hangisinin kullanılacağı sonuca göre belli olacak; `yalin/exploration` dalında | Yalın |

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
| 🔄 | Durum makinesi: keşif → inceleme → raporlama → girişe dönüş (keşif ve dönüş çalışıyor, inceleme ve raporlama yok); `yalin/exploration` dalında | Yalın |
| 🔄 | Süre sınırı ve keşif bitti kararı (`mission_manager` içinde çalışıyor) | Yalın |

## 8. Değerlendirme

| Durum | İş | Sorumlu |
|---|---|---|
| ⬜ | Ölçütler: keşfedilen alan, bulunan kazazede, konum hatası, görev süresi, çarpışma (Çar 16) | Yalın |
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
| ⬜ | Video demo | 20 Aralık | Yalın |
| ⬜ | IEEE formatında rapor | 19 Aralık | Yalın |
| ⬜ | Final sunumu ve canlı demo (hazırlık 20 Aralık'ta biter; son teslim 21 Aralık) | 21 Aralık | Takım |
