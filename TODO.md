# Yapılacaklar

Durum: ⬜ başlanmadı · 🔄 devam ediyor · ✅ bitti · ➖ yapılmadı (bırakıldı).
Bir işe başlayınca durumunu ve sorumlusunu güncelleyin. Proje ilerledikçe tablolara yeni satırlar eklenir.

## İş paylaşımı (2026-12-21, K-044)

> **Not:** Google Cloud makinesinde kullanıcıları yanlışlıkla karıştırdık ve birbirimizin kullanıcısından girip çalıştık.
> Bu yüzden commit'lerde, dal adlarında ve kayıtlarda işler birbirine karışmış görünüyor. **Doğru iş paylaşımı aşağıdakidir**;
> bu dosyadaki sorumlular ve diğer dosyalar buna göre bölünür.

### Yusuf: altyapı, dünya ve değerlendirme

- **Sanal makine ve altyapı:** Google Cloud makinesi, bütçe uyarıları, kurulum script'i (`setup_vm.sh`), gece otomatik kapanma,
  herkese ayrı kullanıcı ve port, işlemcinin adil paylaşımı, en fazla 2 simülasyon kuralı, uzak masaüstü, kamera için Xvfb,
  Claude servis hesabı (K-004–K-008, K-011, K-022, K-023, K-028, K-038).
- **Maden dünyası:** test tüneli (K-012), LTU mağarasından final dünyası `mine_dark.world` (K-033), göçükler ve kaya yığınları.
- **Eğim deneyleri:** robot 15°'ye çıkıyor ama harita 5°'de bozuluyor, final dünyasında rampa yok (K-035); bozuk zemin dünyası;
  rampa için üç lazer denemesi.
- **Değerlendirme:** ground truth kaydı (K-018), `evaluate_runs`, iki final sınavı (D-45, D-48), duvara gömülme düzeltmesi,
  ek ölçütler (harita doğruluğu, yol hatası, kapsama), duvar teması ölçüsü.
- **Deneyler (12):** D-06, D-19, D-40, D-41, D-42, D-45, D-46, D-47, D-48, D-50, D-51, D-52.
- **Teslim:** video demo ve Drive'a yükleme, temiz kurulum denemesi, repoyu hocayla paylaşmak, `package.xml` ve lisans (K-042).

### Yalın: robot, sensörler, kazazede tespiti ve konum

- **Robot ve sensörler:** `sim.launch` (K-009), LiDAR, kamera ve IMU (K-010), klavyeyle sürüş node'u (K-013), robot ışığı (K-017,
  K-026), yerden 0.17 m'de alçak lazer (K-031), sensör gürültüsü (K-036), düzeltilmiş tekerlek modeli (K-034).
- **Kazazede tespiti:** dört yüzü AprilTag'li kutu (K-019, K-020), oturan insan modeli (K-025), rastgele yerleşim (K-024), aynı
  kazazedeyi iki kez saymama (K-021), yanda kaçırılan kazazedeler (K-029), RViz'de işaretleme.
- **Konum hatası ve SLAM:** odometriden gmapping haritasına geçiş (K-027); önce dönüp sonra düz gitmekle hata 0.08 m'ye indi.
- **Navigasyonun temeli:** `move_base` ve DWA ayarları (K-030), dönüş hızı ölçümü, global planlayıcı değişikliği.
- **Deneyler (21):** D-01–D-05, D-07–D-18, D-20–D-23.
- **Teslim:** final sunumu (slaytlar ve konuşma metni `speech.md`).

### Kayra: keşif ve görev mantığı

- **Keşif:** `explore_lite` ile ilk keşif, çabuk vazgeçme ve geri çıkma ayarları, erken "keşif bitti" sorununun çözümü, robotun
  sığmadığı yerleri kapatma.
- **Kendi keşif programımız:** kameranın göreceği zemine göre hedef seçen program (K-032), `explore_lite` ile karşılaştırmalar
  (tünel, mağara, sanal makine), bacaklardan uzak durma.
- **Görev durum makinesi:** keşif, girişe dönüş, takılınca kurtarma, rapor yazma, süre sınırı (`mission_manager`,
  `mission.launch`); tek komutla tam görev ve son kod denemeleri.
- **Geri sürüş:** arka lazerle denendi, kullanılmadı (K-039).
- **Deneyler (19):** D-24–D-39, D-43, D-44, D-49.
- **Teslim:** IEEE raporu (`report/main.tex`), ROS node grafiği (K-041), KPI tablosu (K-040).

## 1. Altyapı

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Google Cloud projesi ve takım üyelerini ekleme (Editor) | Yusuf |
| ✅ | Bütçe uyarıları (25 / 45 USD) | Yusuf |
| ✅ | Sanal makine `me48b-sim` (europe-west1-b, e2-standard-4, Ubuntu 20.04); bkz. `docs/vm.md` | Yusuf |
| ✅ | Kurulum script'i (`scripts/setup_vm.sh`): ROS Noetic, Gazebo ve tüm paketler tek komutla | Yusuf |
| ✅ | Kurulum script'ini yeniden çalıştırma (2026-12-12: Xvfb ve kişiye ayrı `ME48B_SIM_DISPLAY`, kamera için): Yusuf ✅, Kayra ✅ (2026-12-13, kamera ~8 Hz), Yalın ✅ (2026-12-13, kamera ~7 Hz) | Yusuf |
| 🔄 | Uzak masaüstü (XFCE + Chrome Remote Desktop): Yusuf ve Kayra'da çalışıyor; Yalın `docs/vm.md` adımlarını yapacak | Yusuf |
| ✅ | GitHub deposu ve iskelet | Yusuf |
| ✅ | Uzak masaüstünde ekran koruyucuyu kapatma: herkes için animasyon kapalı (2026-12-13, K-028); açık oturumlar bir sonraki uzak masaüstü oturumunda alır | Yusuf |
| ✅ | Claude'un bulut oturumu için servis hesabı (`claude-agent`, K-038): hesap, güvenlik duvarı ve OS Login ayarı; üç IAM rolü; anahtar ortam ayarında. 2026-12-14: bulut oturumundan IAP ile SSH ve `kim-var` çalıştı | Yusuf |
| ✅ | GitHub collaborator davetleri: Kayra ve Yalın kabul etti | Yusuf |

## 2. Ortam (maden dünyası)

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Final dünyası: LTU mağara modelinden 524 m²'lik parça, göçükler ve kaya yığınlarıyla (`mine_dark.world`, K-033); ilk turlarda 5/5 kazazede | Yusuf |
| ✅ | İndirme script'i gerekmedi: final dünyası 0.3 MB, depoda duruyor (`make_mine.py` üretir); `download_worlds.sh` diğer dünyalar için kalıyor | Yusuf |
| ✅ | Eğimli zemin: robot 15°'ye çıkıyor ama 2D LiDAR 5°'yi bile duvar görüyor; final dünyasında rampa yok (D-40, K-035) | Yusuf |
| ✅ | Kaza sonrası sahne: göçükle kapalı geçitler ve kaya yığınları. Bozuk zemin denemesi (`mine_uneven_dark.world`, D-42) hiç koşulmadı; eğimli zemin değerlendirilen robotun dışında kaldı (K-039) | Yusuf |
| ✅ | Kazazede modelleri (AprilTag'li) ve rastgele yerleşim; madende 5 kişi, duvar dibinde, her seferinde farklı yerde (`place_victims`) | Yalın |

## 3. Robot ve sensörler

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Husky'yi dünyada başlatan launch dosyası (`me48b_bringup`: sim, view, teleop; test tüneli) | Yalın |
| ✅ | Sensörler: 2D LiDAR, kamera, IMU hazır (ışık ayrı satırda) | Yalın |
| ✅ | Robot ışığı: karanlıkta 5 m'deki AprilTag her açıda okunuyor (D-07); simülasyonu belirgin yavaşlatmıyor (D-08) | Yalın |
| ✅ | Sensör gürültüsü: ana lazer veri sayfasındaki 12 mm (K-036), diğerlerinde vardı; bu ayarla 8/8 eve dönüş, 40/40 kazazede (D-44) | Yalın |

## 4. Lokalizasyon ve haritalama

| Durum | İş | Sorumlu |
|---|---|---|
| ➖ | EKF ile odometri + IMU birleştirme: kendi ayarımız yapılmadı, sona kadar Husky'nin kendi `robot_localization` ayarı (tekerlek + IMU) kullanıldı; harita konumunu SLAM düzeltiyor. Eski notlar: Kazazede turlarında EKF 1-2 m kayıyor, sanal makinede de (D-14); düz sürüşte kaymıyor, kıvrılarak sürüşte kayıyor; önce dönüp sonra düz gidince hata %42 azalıyor (D-15) | Yalın |
| ✅ | SLAM (gmapping): test tünelinde 41.6 m'de son konum hatası 3 cm (K-027); madende final sınavında kullanıldı (D-48) | Yalın |
| ✅ | Değerlendirme için gerçek konumu (ground truth) kaydetme: `roslaunch me48b_navigation ground_truth.launch` | Yusuf |

## 5. Navigasyon ve keşif

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | move_base ayarları (global_planner, DWA; ilerlerken dönüşü sınırlamak SLAM hatasını ciddi azaltıyor, D-15, D-22) | Yalın |
| ✅ | Keşif: kendi programımız (kameranın göreceği yere göre hedef seçen) seçildi (D-38, D-39, D-41, K-032); final sınavında kullanıldı (D-48) | Kayra |

## 6. Kazazede tespiti

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | AprilTag tespiti (apriltag_ros): karanlıkta 5 m'den her açıda okuyor, sanal makinede de doğrulandı (`docs/experiments` D-07); kararlar `docs/kazazede_tespiti.md` dosyasında | Yalın |
| ✅ | Tespiti harita koordinatına çevirme, aynı kazazedeyi tekrar saymama: madende final sınavında 100/100, ortalama hata 0.11 m (D-48) | Yalın |
| ✅ | Yanda kalan kazazedeler: kamera planlı keşifle çözüldü; madende 100/100 (D-12, K-029, D-48) | Yalın |
| ✅ | Kazazedeleri RViz'de işaretleme: `/victims` RViz ayarında ekli, görüntüde kontrol edildi (D-09) | Yalın |

## 7. Görev mantığı

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Durum makinesi: keşif, girişe dönüş, takılınca kurtarma, sonunda rapor (harita + konumlar); `roslaunch me48b_mission mission.launch` her şeyi başlatır. Final sınavında 20/20 eve dönüş (D-48) | Kayra |
| ✅ | Süre sınırı ve keşif bitti kararı (`mission_manager`; keşif en çok 2400 s, D-44) | Kayra |

## 8. Değerlendirme

| Durum | İş | Sorumlu |
|---|---|---|
| ✅ | Ölçütler: alan, kazazede, konum hatası, süre, yol, takılma, dokunma: `rosrun me48b_mission evaluate_runs KLASÖR --world mine` | Yusuf |
| ✅ | Farklı kazazede yerleşimleriyle tekrarlı deneyler: madende 20 görülmemiş yerleşim, 20/20 eve dönüş, 100/100 kazazede, ortalama hata 0.11 m (final sınavı D-48, K-037) | Yusuf |

## 9. Uzantılar (zaman kalırsa)

| Durum | İş | Sorumlu |
|---|---|---|
| ➖ | İletişim kısıtı ve röle bırakma: zaman kalmadı | |
| ➖ | Kazazedeye yaklaşıp konumu iyileştirme: gerek kalmadı (ortalama hata 0.11 m) | |

## 10. Teslimler

| Durum | İş | Tarih | Sorumlu |
|---|---|---|---|
| ✅ | Proje tanımı (Moodle template) | gönderildi | |
| ⬜ | Ara değerlendirme (progress review) | ? | |
| ✅ | Video demo: yerleşim 124, 1967 s, 5/5, eve döndü; kısa (25x, 79 s) ve uzun (33 dk) mp4, kareler ve görev raporu Yalın'ın bilgisayarında `me48B/video/` (Git'te değil) | 20 Aralık | Yusuf |
| ✅ | IEEE formatında rapor (`report/main.tex`, derlenmiş hali `report/main.pdf`, 6 sayfa): bütün bölümler, ROS node grafiği (K-041), KPI tablosu (K-040); "Contributions" (K-044) takımca onaylandı, kırmızı not silindi (2026-12-21). `main.tex` değişirse PDF yeniden derlenmeli | 21 Aralık | Kayra |
| ⬜ | Moodle'a yüklemek (21 Aralık 23:59'a kadar): rapor (`report/main.pdf`), kod (repo) ve slaytlar (`presentation/slides.pptx`) | 21 Aralık | |
| 🔄 | Final sunumu (22 Aralık, VYKM1, 15 dk, herkes hazır bulunacak): slaytlar hazır; 8, 9 ve 14. slaytlardaki ifadeler kayıtlara göre düzeltildi (2026-12-21). **Canlı demo yok** (K-043). Video slayta gömülü değil: `gorev_kisa_25x.mp4` sunum bilgisayarına indirilmeli | 22 Aralık | Yalın |
| ✅ | Slaytları güncellemek: 3 yeni slayt (ROS node grafiği, KPI tablosu, harita/yol/kapsama ve duvar teması), 2. slayttaki ölçüt listesi; 14 slayt, konuşmacı notlarıyla (`presentation/build_slides.js`) | 19 Aralık | Yalın |
| 🔄 | Konuşma metni: `presentation/speech.md`; 1–5 Yalın, 6–10 Kayra, 11–15 Yusuf (~14:45, video dahil). Kalan: provada süreyi ölçmek, gerekirse kısaltmak | 22 Aralık | Yalın |
| ⬜ | Son slayttaki repo linki (`github.com/EkremYlc/me48b-project`): kod nasıl teslim edilecekse (bu repo, yeni repo ya da Moodle'a zip) ona göre değiştirmek; `build_slides.js` içinde, sonra slaytları yeniden üretmek | 21 Aralık | Yalın |
| ✅ | Videoyu Drive'a yüklemek: iki mp4 [klasör](https://drive.google.com/drive/folders/168X8H_6BCNLsMfZwUw76MTtgGABJGN8_)'de, linke sahip herkes açabiliyor (2026-12-20 girişsiz denendi); link README'de | 20 Aralık | Yusuf |
| ⬜ | Temiz kurulum denemesi (`docs/plan.md` 20 Aralık): boş bir Ubuntu 20.04'te (ya da makinede yeni bir kullanıcıyla) `setup_vm.sh` ve `mission.launch` baştan çalışıyor mu? Hoca kodu kendisi kurmak isterse bunu bilmiyoruz | 20 Aralık | Yusuf |
| ✅ | `package.xml` dosyaları: eksik bağımlılıklar eklendi (`me48b_worlds` python3-numpy, python3-yaml; `me48b_navigation` python3-numpy; `me48b_bringup` xvfb; makinede `rosdep check` temiz, 2026-12-19). Lisans BSD-3-Clause yapıldı (K-042, `LICENSE`). Sorumlular üç kişi, okul e-postalarıyla | 21 Aralık | Yusuf |
| ✅ | README'deki depo düzeni tablosu: rapor `report/`, slaytlar `presentation/` klasöründe (önce `docs/` yazıyordu) | 19 Aralık | Yusuf |
| ⬜ | Repoyu hocayla paylaşmak: hoca repoyu istiyor; repo private, sahibi Yusuf (`EkremYlc`), Settings → Collaborators'dan hocayı ekleyecek | 21 Aralık | Yusuf |
| ✅ | TA'ya yapay zekâ kullanımını sormak: Yalın sordu (15 Aralık). Cevap (görsel `TAmail.jpeg`, Yusuf'un bilgisayarında, Git'te değil): son ödevle aynı, istenen araç kullanılabilir ama sistemin ne yaptığı ayrıntılı açıklanmalı | 19 Aralık | Yalın |
| ✅ | Final sınavı (K-037): ilk deneme D-45 geçemedi (99/100); ikinci deneme D-48 geçti (20/20, 100/100, 0.106 m) | 15 Aralık | Yusuf |
