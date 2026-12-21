# Kararlar

Projede alınan bütün kararlar burada tutulur: neye karar verildi, hangi seçenekler arasında kalındı, neden bu
seçildi. Amaç, aylar sonra (rapor yazarken, sunumda soru gelince ya da bir şeyi değiştirmek isterken) "bunu neden
böyle yaptık?" sorusunun cevabını tek yerde bulmak ve aynı tartışmayı tekrar açmamak.

## Bu dosyanın kullanım kuralları

1. **Ne zaman yazılır?** Şunlardan biri olduğunda:
   - birden fazla seçenek arasından seçim yapıldığında,
   - geri alması zor ya da pahalı bir şey yapıldığında (kurulum, kredi harcayan ayar, paket yapısı),
   - karar başka bir takım üyesinin işini etkilediğinde (topic adı, frame, klasör, iş paylaşımı),
   - `docs/plan.md`'den sapıldığında ya da bir kural (`CLAUDE.md`, `TODO.md` kuralları) değiştiğinde.

   Yazılmaz: kodun içindeki küçük tercihler (değişken adı, fonksiyon bölme vb.). Emin değilseniz yazın.
2. **Ne zaman?** Kararla **aynı dalda ve aynı birleştirmede**. Karar dosyası güncellenmeden iş `main`'e
   birleştirilmez.
3. **Numara** sırayla verilir (K-001, K-002, ...) ve **kayıtlar silinmez**. Karar değişirse eski kaydın durumu
   "Değiştirildi → K-0xx" yapılır ve yeni bir kayıt açılır; böylece geçmiş kaybolmaz.
4. **Durum** şunlardan biridir:
   - **Önerildi:** henüz onaylanmadı; onaylanınca "Kabul edildi" yapılır.
   - **Kabul edildi:** geçerli karar.
   - **Değiştirildi → K-0xx:** yerine yeni bir karar geldi.
   - **Vazgeçildi:** önerildi ama uygulanmadı (neden vazgeçildiği yazılır).
5. **Gerekçe kaynaklı olur:** teorik bir gerekçe varsa `CLAUDE.md`'deki teorik bilgi kuralı geçerlidir (ders notu,
   lab, kitap bölümü ya da web adresi). Ölçüme dayanıyorsa ölçüm ve tarihi yazılır. **Tahmin ya da varsayım
   varsa açıkça "tahmin" diye belirtilir.**
6. **Kısa tutulur.** Ayrıntı başka bir dosyadaysa (`docs/plan.md`, `docs/vm.md`, kod yorumu) oraya bağlantı verilir,
   tekrar yazılmaz.
7. **Takımı etkileyen kararlar** gruba da yazılır; "Kim" alanına kararı veren kişi ya da "Takım" yazılır.
8. **Yeni bir öneri yapmadan önce** bu dosyaya bakılır: aynı konu daha önce karara bağlanmışsa ya ona uyulur ya da
   bilerek değiştirilir (kural 3).
9. **Özet tablosu** her yeni kayıtta güncellenir. Henüz karara bağlanmamış konular en alttaki "Bekleyen kararlar"
   listesinde durur; karara bağlanınca oradan silinip kayıt açılır.

### Kayıt şablonu

```markdown
### K-0xx: Kısa başlık
- **Tarih:** YYYY-AA-GG · **Durum:** Kabul edildi · **Kim:** isim ya da Takım
- **Bağlam:** Neden bir karar gerekti? (1–2 cümle)
- **Seçenekler:**
  1. Seçenek A: artısı / eksisi
  2. Seçenek B: artısı / eksisi
- **Karar:** Hangisi seçildi.
- **Gerekçe:** Neden; kaynak ya da ölçüm. Tahmin varsa "tahmin" diye belirt.
- **Sonuçları:** Neyi etkiler, neye dikkat edilmeli, ne olursa yeniden bakılır.
```

## Özet

| No | Karar | Tarih | Durum |
|---|---|---|---|
| K-001 | Proje konusu: maden kazası sonrası arama robotu (yedek: hastane teslimat) | ≤ 2026-12-02 | Kabul edildi |
| K-002 | Robot: Clearpath Husky (yedek: Jackal) | ≤ 2026-12-02 | Kabul edildi |
| K-003 | Yöntemler: EKF, gmapping, move_base + DWA, explore_lite, AprilTag | ≤ 2026-12-02 | Kabul edildi |
| K-004 | Simülasyon makinesi: Google Cloud e2-standard-4, GPU'suz | 2026-12-02 | Kabul edildi |
| K-005 | Gece otomatik kapanma makinenin içindeki cron ile | 2026-12-02 | Kabul edildi |
| K-006 | Herkese ayrı Linux kullanıcısı, ayrı ROS master ve Gazebo portu | 2026-12-02 | Kabul edildi |
| K-007 | Uzak masaüstü: XFCE + Chrome Remote Desktop 157 (sabitlendi), klavye yalnız Türkçe Q | 2026-12-02 | Kabul edildi |
| K-008 | Gazebo varsayılan olarak penceresiz, görselleştirme RViz'de | 2026-12-02 | Kabul edildi |
| K-009 | Kendi `sim.launch` dosyamız (Husky'nin hazır launch'ı yerine) | 2026-12-12 | Kabul edildi |
| K-010 | Sensörler: LMS1xx LiDAR, kendi kamera ayarımız (10 FPS, 640×480), Husky IMU'su | 2026-12-12 | Kabul edildi |
| K-011 | Penceresiz Gazebo'da kamera için kişiye ayrı Xvfb ekranı | 2026-12-12 | Kabul edildi |
| K-012 | Maden dünyası seçilene kadar L şeklinde test tüneli | 2026-12-12 | Kabul edildi |
| K-013 | Klavye sürüşü için kendi WASD node'umuz | 2026-12-12 | Kabul edildi |
| K-014 | Git akışı: kişisel kısa ömürlü dallar, `main`'e onayla birleştirme | ≤ 2026-12-02 | Kabul edildi |
| K-015 | `TODO.md` kuralları | 2026-12-12 | Kabul edildi |
| K-016 | İş paylaşımı: dünya Kayra, kazazede tespiti Yalın, konum ve harita Yusuf | 2026-12-13 | Değiştirildi → K-044 |
| K-017 | Robot ışığı Yusuf'tan Yalın'a geçti | 2026-12-13 | Kabul edildi |
| K-018 | Ground truth: Gazebo P3D eklentisi + kayıt node'u | 2026-12-13 | Kabul edildi |
| K-019 | Kazazede işareti: dört yanı ayrı numaralı AprilTag olan kutu (`tag36h11`, 20 cm) | 2026-12-13 | Kabul edildi |
| K-020 | Etiket 5 m'den, karanlıkta robotun kendi ışığıyla okunmalı | 2026-12-13 | Kabul edildi |
| K-021 | Kazazede sayımı ve konumu: kutu başına tek kazazede, ağırlıklı ortalama | 2026-12-13 | Kabul edildi |
| K-022 | İşlemci kişi başına adil paylaşılır (systemd `CPUWeight`, sert sınır yok) | 2026-12-13 | Kabul edildi |
| K-023 | Aynı anda en fazla 2 simülasyon; kameraya ya da ölçüme bağlı işler tek başına | 2026-12-13 | Kabul edildi |
| K-024 | Rastgele yerleşim: duvar dibine, tohum (seed) numarasıyla tekrarlanabilir | 2026-12-13 | Kabul edildi |
| K-025 | Kazazede: oturan insan modeli, etiketli kutu yanındaki 0.8 m'lik sandığın üstünde | 2026-12-13 | Kabul edildi |
| K-026 | Robot ışığı: kameranın üstünde, öne bakan tek spot | 2026-12-13 | Kabul edildi |
| K-027 | gmapping ayarları; uyarlamalı ızgara kullanılmıyor | 2026-12-13 | Kabul edildi |
| K-028 | Uzak masaüstünde ekran koruyucu animasyonu herkes için kapalı | 2026-12-13 | Kabul edildi |
| K-029 | Kameranın yanda kaçırdığı kazazedeler: dönüş yolunda da arama, gerekirse durup dönme | 2026-12-13 | Kabul edildi |
| K-030 | move_base ayarları (dönüş filtresi görevde kapalı) | 2026-12-14 | Kabul edildi |
| K-031 | Yerden 0.17 m'de ikinci, alçak lazer (yatan bacaklar için) | 2026-12-14 | Kabul edildi |
| K-032 | Keşif: hazır `explore_lite` yerine kendi keşif programımız | 2026-12-14 | Önerildi |
| K-033 | Final dünyası: LTU mağara modelinden bir parça + göçükler (`mine_dark.world`) | 2026-12-14 | Kabul edildi |
| K-034 | Düzeltilmiş Husky tekerlek modeli (`me48b_husky.urdf.xacro`, çarpan 1.2) | 2026-12-14 | Kabul edildi |
| K-035 | Final dünyasında rampa yok (2D LiDAR rampayı duvar görüyor) | 2026-12-14 | Kabul edildi |
| K-038 | Claude'un bulut oturumu için servis hesabı ve IAP ile SSH | 2026-12-14 | Kabul edildi |
| K-040 | Raporda KPI tablosu; duvar teması ölçüsü eklendi; 1.4 kat eşiği sonradan değiştirilmedi | 2026-12-19 | Kabul edildi |
| K-041 | Rapordaki ROS node grafiği koddan elle çizildi (Graphviz), rqt_graph ekran görüntüsü değil | 2026-12-19 | Kabul edildi |
| K-042 | Proje lisansı BSD-3-Clause; paket sorumluları üç takım üyesi | 2026-12-19 | Kabul edildi |
| K-043 | Final sunumunda canlı demo yok | 2026-12-19 | Kabul edildi |
| K-044 | İş paylaşımının düzeltilmesi: Yusuf altyapı/dünya/değerlendirme, Yalın robot/tespit/konum, Kayra keşif/görev | 2026-12-21 | Kabul edildi |

## Kayıtlar

### K-001: Proje konusu
- **Tarih:** ≤ 2026-12-02 (tam tarih kayıtlı değil) · **Durum:** Kabul edildi · **Kim:** Takım
- **Bağlam:** Dönem projesi için gerçek bir problemi çözen, 3 kişi için yapılabilir ve internette hazır kaynağı
  (Gazebo dünyası, model, Noetic paketi) bol bir konu gerekiyordu.
- **Seçenekler** (filtreden geçen 5 konu):
  1. Maden kazası sonrası arama robotu
  2. Hastane UV dezenfeksiyon robotu
  3. Hastane ilaç ve numune teslimat robotu
  4. Tarlada yabani ot tespiti (Field Robot Event `virtual_maize_field`)
  5. Uzun tünelde lokalizasyon (UWB + EKF)

  Elenenler: grizu/gaz kaynağı bulma (GADEN artık ROS 2'de), drone içeren her şey (3 kişi için zor), tünel
  deformasyon denetimi ve taşıma filosu (kaynak az), yarış/BARN/formasyon (somut problem çözmüyor), insan takibi
  (Gazebo'daki insan modelleri tepkisiz, GPU gerekebilir).
- **Karar:** 1, maden arama robotu. Yedek: 3, hastane teslimat robotu.
- **Gerekçe:** Gerçek bir problem (Soma 2014, Amasra 2022), DARPA SubT sayesinde hazır kaynak ve dünya var.
  Ayrıntı: `docs/plan.md` bölüm 1–2.
- **Sonuçları:** Paket yapısı projeye bağlı değil; yedek projeye geçmek gerekirse paketler aynen kalır. Geçen yıl
  yapılmış "tabela okuyarak konum bulma" projesine benzememesi için lokalizasyon "katkı" olarak sunulmaz.

### K-002: Robot
- **Tarih:** ≤ 2026-12-02 · **Durum:** Kabul edildi · **Kim:** Takım
- **Seçenekler:**
  1. Clearpath Husky: gerçek yeraltı aramalarında kullanılmış, Noetic'te apt ile kuruluyor.
  2. TurtleBot3: LiDAR'ı (LDS-01) en fazla 3.5 m ölçüyor, tünel için kısa.
  3. Clearpath Jackal: Husky'den küçük.
- **Karar:** Husky; tüneller dar çıkarsa Jackal.
- **Gerekçe ve kaynaklar:** `docs/plan.md` bölüm 4, "Neden Husky?" (NeBula, arXiv 2103.11470; ROBOTIS e-Manual).
- **Sonuçları:** Husky skid-steer: dönerken tekerlekler kayar, tekerlek odometrisi tek başına güvenilmez
  (Siegwart §2.3.2.3, s. 42). Bu yüzden IMU ve EKF gerekli (K-003). Simülasyonda `diff_drive_controller` ile
  diferansiyel sürüş gibi kontrol edilir.

### K-003: Yöntemler
- **Tarih:** ≤ 2026-12-02 · **Durum:** Kabul edildi · **Kim:** Takım
- **Karar:** Lokalizasyon `robot_localization` EKF (tekerlek + IMU), SLAM `gmapping` (yedek `slam_toolbox`),
  navigasyon `move_base` + DWA, keşif `explore_lite`, kazazede tespiti AprilTag + `apriltag_ros`, görev mantığı
  kendi durum makinemiz.
- **Seçenekler, gerekçeler ve kaynaklar:** `docs/plan.md` bölüm 4 (tablo ve "Gerekçeler ve kaynaklar").
- **Sonuçları:** Kazazede yerine AprilTag kullanmak tespiti basitleştirir; ileride renk ya da YOLO'ya geçilebilir.

### K-004: Simülasyon makinesi
- **Tarih:** 2026-12-02 · **Durum:** Kabul edildi · **Kim:** Takım (kredi Yalın'ın)
- **Bağlam:** ROS Noetic Ubuntu 20.04 istiyor; takımın bilgisayarlarında ortak bir ortam yok.
- **Seçenekler:**
  1. Google Cloud sanal makinesi (Yalın'ın 50 USD eğitim kredisi): herkes aynı ortamda, ama GPU yok.
  2. Yusuf'un bilgisayarında WSL2 + Ubuntu 20.04: RTX 3050 ile hızlı Gazebo, ama C: diskinde ~17 GB boş
     (20–30 GB gerekir) ve diğerleri kullanamaz.
  3. GPU'lu bulut makinesi: kredi hızla biter.
- **Karar:** 1. `me48b-sim`: europe-west1-b, e2-standard-4 (4 çekirdek, 16 GB), 50 GB pd-balanced, GPU'suz.
  Ubuntu 20.04 imajı deprecated olduğu için `ubuntu-2004-focal-v20250606` adıyla sabitlendi.
- **Gerekçe:** Takımın ortak ortamı olur; maliyet saatte ~0.13–0.15 USD, yani 50 USD ile yaklaşık 300 saat
  (tahmin: kurulum sırasında yapılan hesap, fatura ile doğrulanmadı).
- **Sonuçları:** GPU olmadığı için Gazebo penceresi yavaş (K-008). Kredi biterse `scripts/setup_vm.sh` yerel bir
  Ubuntu 20.04 / WSL2'de çalıştırılır. Makineyi büyütmek ya da GPU eklemek takım kararıdır (`CLAUDE.md`).

### K-005: Gece otomatik kapanma
- **Tarih:** 2026-12-02 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Seçenekler:**
  1. Google'ın instance schedule özelliği: Yusuf'un Editor rolü gereken izni veremiyor.
  2. Makinenin içinde cron: 01:55–06:55 her saat kontrol, `uyanik-kal` ile 1 saat erteleme.
- **Karar:** 2. Ayrıntı: `CLAUDE.md` kredi kuralları ve `docs/vm.md`.

### K-006: Kişiye ayrı kullanıcı ve portlar
- **Tarih:** 2026-12-02 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Seçenekler:**
  1. Herkes aynı Linux kullanıcısı: GitHub girişi, commit'ler ve dosyalar karışır.
  2. Herkes kendi kullanıcısı, ortak ROS master: aynı anda çalışanlar birbirinin topic'lerini görür, aynı adlı
     node'lar birbirini kapatır (HW2: "Two nodes with the same name kill each other").
  3. Herkes kendi kullanıcısı ve kendi ROS master / Gazebo portu.
- **Karar:** 3. `ROS_MASTER_URI` portu 11311 + UID − 1000, `GAZEBO_MASTER_URI` portu 11345 + UID − 1000.
- **Gerekçe:** Ders Lab 3, Part 2'deki `ROS_MASTER_URI` yalıtımının aynısı.

### K-007: Uzak masaüstü
- **Tarih:** 2026-12-02 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Karar:** XFCE + Chrome Remote Desktop. CRD 159 glibc 2.34 istediği için (Ubuntu 20.04'te 2.31) 157 sürümü
  kurulup `apt-mark hold` ile sabitlendi. Terminal `xfce4-terminal`, klavye düzeni yalnızca Türkçe Q.
- **Gerekçe:** "tr,us" düzeninde aktif grup US'te kalıyordu ve Türkçe harfler yazılmıyordu; eski xterm de Türkçe
  harf yazmıyordu. Ayrıntı: `docs/vm.md`.

### K-008: Gazebo varsayılan olarak penceresiz
- **Tarih:** 2026-12-02 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Seçenekler:**
  1. Gazebo penceresi (gzclient) her zaman açık.
  2. Gazebo penceresiz, robot ve harita RViz'de izlenir; pencere gerektiğinde `gui:=true` ile açılır.
- **Karar:** 2.
- **Gerekçe (ölçüm, 2026-12-02, boş dünya, pencere açık):** gzclient %202 CPU, gzserver %63, RTF 0.92, pencere
  3 FPS'nin altında. Penceresiz (2026-12-12, test tüneli): RTF 0.98–1.00, gzserver ~1 çekirdek.

### K-009: Kendi sim.launch dosyamız
- **Tarih:** 2026-12-12 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Seçenekler:**
  1. `husky_gazebo/empty_world.launch`: pencere hep açık, joystick node'u joystick olmadığı için hata veriyor,
     sensörler sadece `HUSKY_*` ortam değişkenleriyle açılıyor.
  2. Kendi `me48b_bringup/launch/sim.launch` dosyamız: `husky_control/control.launch`'taki node'lar, joystick'siz;
     sensörler xacro argümanıyla açılır.
- **Karar:** 2.
- **Gerekçe:** Robot her makinede aynı olur (ortam değişkenine bağlı değil), pencere seçimli olur.
- **Sonuçları:** EKF şimdilik Husky'nin `localization.yaml` ayarıyla çalışıyor (`enable_ekf` argümanı); kendi EKF
  ayarımız `me48b_navigation`'a taşınacak.

### K-010: Sensör seçimi ve kamera ayarı
- **Tarih:** 2026-12-12 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Seçenekler:**
  - LiDAR: Husky'nin SICK LMS1xx seçeneği (270°, 0.1–30 m, 50 Hz) ya da Hokuyo UST10 (menzili incelenmedi).
  - Kamera: Husky'nin Blackfly seçeneği (30 FPS, 720×540, değiştirilemiyor), Realsense D435 (derinlik de var,
    daha ağır) ya da aynı Blackfly makrosuyla kendi ayarımız.
- **Karar:** LMS1xx; kamera `me48b_bringup/urdf/me48b_extras.urdf.xacro` ile 10 FPS, 640×480, LiDAR'ın üstünde
  ve 0.15 rad aşağı eğik; IMU Husky'nin kendi `/imu/data`'sı.
- **Gerekçe:** Tünel için uzun menzil; GPU'suz makinede kamera maliyetini düşürmek; AprilTag için 640×480 yeterli
  (tahmin; Yalın'ın testleriyle doğrulanacak).
- **Sonuçları:** Husky modelinde GPS eklentisi var (`/navsat/fix`); proje GPS'siz olduğu için kullanılmaz.

### K-011: Penceresiz Gazebo'da kamera için Xvfb
- **Tarih:** 2026-12-12 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Bağlam:** Ekran yokken gzserver kamera sensörünü hiç oluşturmuyor; `/camera/image_raw` yayınlanmıyor (LiDAR
  çalışıyor). SSH oturumunda ekran yok.
- **Seçenekler:**
  1. Simülasyonu sadece uzak masaüstünde çalıştırmak.
  2. Her seferinde `xvfb-run` ile elle başlatmak.
  3. `sim.launch`'un kendisi görünmez bir ekran (Xvfb) açsın; numara kişiye ayrı.
- **Karar:** 3. Ekran numarası `ME48B_SIM_DISPLAY` = :(90 + UID − 1000), `setup_vm.sh` yazar.
- **Sonuçları:** Görüntü işlemcide çizildiği için kamera ~7–8 Hz (10 istenir). Herkes `setup_vm.sh`'i yeniden
  çalıştırdı (2026-12-13).

### K-012: Test tüneli
- **Tarih:** 2026-12-12 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Karar:** Maden dünyası seçilene kadar `me48b_worlds/worlds/test_tunnel.world` (3 m genişlik, L şeklinde, bir kaya
  yığını ve bir sütun) varsayılan dünya. Konum, harita ve kazazede tespiti işleri bunda geliştirilir.
- **Sonuçları:** Ayarlar gerçek maden dünyasında yeniden denenmeli (özellikle gmapping; uzun düz tünel riski,
  `docs/plan.md` bölüm 5).

### K-013: Kendi klavye sürüş node'umuz
- **Tarih:** 2026-12-12 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Seçenekler:**
  1. `teleop_twist_keyboard`: tuşları sabit (U I O / J K L / M , .); Türkçe düzende "i" tuşu "ı", "m"den sonraki
     tuşlar "ö" ve "ç" yazıyor, yarısı çalışmıyor.
  2. Kendi node'umuz (`me48b_bringup/scripts/teleop_keyboard`): WASD ve ok tuşları.
- **Karar:** 2. Tuş basılıyken sürer, bırakınca 0.8 s sonra durur; boştayken yayın yapmaz.
- **Gerekçe:** WASD ve ok tuşları Türkçe ve İngilizce düzende aynı yerde. Boştayken yayın yapmaması, `twist_mux`'ta
  düşük öncelikli navigasyon komutlarını engellememesi için.

### K-014: Git iş akışı
- **Tarih:** ≤ 2026-12-02 · **Durum:** Kabul edildi · **Kim:** Takım
- **Karar:** Herkes kendi `isim/konu` dalında çalışır; dallar kısa ömürlüdür; `main`'e birleştirme o kişinin
  onayıyla yapılır; takım arkadaşı incelemesi beklenmez. Ayrıntı: `CLAUDE.md` GitHub kuralları.

### K-015: TODO.md kuralları
- **Tarih:** 2026-12-12 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Bağlam:** Bir takım arkadaşının yapması gereken iş (kurulum script'ini yeniden çalıştırma) TODO'ya yazılmadan
  unutulmuştu.
- **Karar:** İşe başlamadan TODO okunur; durum işle aynı dalda güncellenir; takım arkadaşlarının işleri satır olarak
  eklenir; Claude hatırlatır. Ayrıntı: `CLAUDE.md` TODO.md kuralları.

### K-016: İş paylaşımı
- **Tarih:** 2026-12-13 · **Durum:** Değiştirildi → K-044 · **Kim:** Takım
- **Karar:**
  - Kayra: maden dünyası (TODO bölüm 2, satır 1–3), klasör `me48b_worlds/worlds/`, `scripts/`.
  - Yalın: kazazede modeli ve tespiti (bölüm 2 satır 4, bölüm 6), klasör `me48b_worlds/models/`, `me48b_mission/`.
  - Yusuf: konum ve harita (bölüm 4, sensör gürültüsü), klasör `me48b_navigation/`.
- **Gerekçe:** Üç iş birbirini beklemeden test tünelinde geliştirilebilir ve her biri ayrı klasörde olduğu için
  dosyalar çakışmaz.
- **Sonuçları:** Ortak arayüzler sabit kalmalı: `/front/scan`, `/camera/image_raw`, frame'ler
  `map → odom → base_link` (REP 105). Yalın'ın tespiti SLAM gelene kadar `odom` frame'inde çalışır.

### K-017: Robot ışığı Yalın'a geçti
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Karar:** Robot ışığı ayrı bir TODO satırı oldu ve Yusuf'tan Yalın'a geçti. Ölçüt: karanlıkta 5 m'deki AprilTag
  okunabilmeli.
- **Gerekçe:** Işığın yeterli olup olmadığını en iyi kazazede tespitini yapan kişi test eder.

### K-018: Ground truth nasıl alınacak
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Bağlam:** EKF ve SLAM'in doğruluğunu ölçmek için robotun gerçek konumu gerekiyor; robot bunu kullanmaz, sadece
  değerlendirme içindir (`docs/plan.md` bölüm 3).
- **Seçenekler:**
  1. `/gazebo/model_states`: bütün modellerin konumu, her fizik adımında (1000 Hz) yayınlanır; fazla.
  2. Gazebo P3D eklentisi robot modeline eklenir: robotun gerçek konumu `nav_msgs/Odometry` olarak 50 Hz'de
     `/ground_truth/odom`'a yayınlanır; EKF çıktısıyla aynı mesaj tipi.
- **Karar:** 2, artı bir kayıt node'u (`me48b_navigation/scripts/ground_truth_logger`): başlangıç konumu farkını çıkarır (maden girişi = orijin), gerçek konum,
  EKF ve tekerlek odometrisini `~/me48b_results/` altına CSV olarak yazar, kapanınca hata özeti verir.
  Node `me48b_navigation`'a konur (`CLAUDE.md`'deki paket tablosu buna göre güncellenir).
- **Sonuçları:** `/ground_truth/odom` robotun hiçbir node'u tarafından okunmaz. Hizalanmış gerçek konum
  `/ground_truth/aligned`'da (RViz'de yeşil oklar). Başlangıç konumu `sim.launch`'tan `/me48b/spawn_pose` parametresiyle
  gelir; EKF'nin robotla birlikte başladığı varsayılır. SLAM gelince `frame_id:=map` ile haritadaki konum da
  karşılaştırılacak.
- **İlk ölçüm (2026-12-13, test tüneli, 4.9 m sürüş, içinde yerinde 2 tur dönüş):** EKF son konum hatası
  0.13 m (%2.7), yön hatası 0.0°; sadece tekerlek odometrisi 0.33 m (%6.8), yön hatası 33.6°. Skid-steer
  dönüşündeki kaymanın tekerlek odometrisini bozduğu, IMU'nun yönü düzelttiği görülüyor (K-002).

### K-019: Kazazede işareti
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Seçenekler:**
  1. Göğüste yukarı bakan tek etiket: en doğal görünen, ama alçaktaki kameradan 5 m'de çok yatık görünür.
  2. Kazazedenin yanlarında dik etiketler: tek yüze konursa diğer yönden gelen robot göremez.
  3. Kazazedenin yanında dört yan yüzü etiketli kutu: her yönden görünür, ama daha yapay.
- **Karar:** 3. Kutu 30 cm, etiket 20 cm, aile `tag36h11`. Kazazede N'nin numaraları 4N–4N+3; dördü
  `apriltag_ros`'ta tek grup ("tag bundle"), konum kutunun merkezi için hesaplanır.
- **Gerekçe:** Robotun hangi yönden yaklaşacağı bilinmiyor. Yüzlerin numaraları farklı, çünkü `apriltag_ros` bir
  görüntüde iki kez gördüğü numarayı siler (kaynak: `docs/plan.md` bölüm 4).
- **Sonuçları:** Kutular `me48b_worlds/scripts/make_victim_box.py` ile üretilir. Okuma yetersiz kalırsa etiket
  büyütülür ya da `tagStandard41h12` denenir.

### K-020: Okuma mesafesi ve karanlık
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yalın (5 m), Takım (karanlık ortam)
- **Seçenekler:**
  1. Yakından okuma (2–3 m): küçük etiket yeter, ama robot kazazedenin yanından geçip kaçırabilir (tahmin).
  2. Uzaktan okuma (5 m): büyük etiket gerekir, uzak ölçümlerin konum hatası daha fazla.
- **Karar:** 2. Hedef karanlıkta, robotun kendi ışığıyla doğrulanacak; aydınlık tünel sadece ilk kurulum için.
- **Gerekçe:** Uzaktan okunan etiket yakından da okunur; konum yakın ölçümlerle iyileştirilir (K-021).
- **Sonuçları:** Robot ışığı (K-017) 5 m'yi aydınlatmalı; ışık gelince maden dünyası karartılmalı (Yusuf).

### K-021: Kazazede sayımı ve konumu
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Seçenekler:** Tekrar saymama için kutuya özel numara ya da mesafe eşiği; konum için düz ortalama, medyan ya da
  ağırlıklı ortalama.
- **Karar:** Her kutu tek kazazede. Konum `1/σ²` ağırlıklı ortalama; kameranın arkasında çıkan ölçüm (z ≤ 0) atılır.
- **Gerekçe:** Mesafe eşiği yakın iki kazazedeyi tek sayabilir (tahmin). Ağırlıklı ortalama yakın ölçümlere daha çok
  güvenir: Siegwart §5.6.3.1, s. 229-230. Sayılar ve ayrıntılar: `docs/kazazede_tespiti.md` bölüm 4.
- **Sonuçları:** SLAM'den gelen konum hatasını düzeltmez. Sayılar Gazebo ölçümüyle ayarlanacak.
- **Düzeltme (2026-12-13, D-10):** Konum baştan başlatılırken yeni ölçümlerin toplam ağırlığı eskisinden az olmamalı;
  yoksa odometri kayınca uzaktan gelen birkaç ölçüm iyi konumu siliyordu.

### K-022: İşlemcinin kullanıcılar arasında paylaşılması
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yusuf (takıma bildirildi)
- **Bağlam:** Üç kişi aynı 4 çekirdekli makinede paralel çalışıyor. İki simülasyon aynı anda açıkken yük 11'e çıktı;
  bir kişinin fazla iş açması herkesi yavaşlatıyordu.
- **Seçenekler:**
  1. systemd `CPUWeight` (adil pay): her kullanıcının süreçleri tek paket sayılır, işlemci kişi başına eşit bölünür;
     sınır sabit değil, tek kişi varsa bütün çekirdekleri kullanır.
  2. systemd `CPUQuota` (sert sınır): her kişiye sabit tavan (ör. 1.33 çekirdek); makine boşken bile tavan aşılamaz.
  3. `taskset` ile çekirdek ayırma: herkese sabit çekirdekler; boş çekirdekler başkasına geçmez, elle yönetilir.
  4. Sırayla çalışma: paylaşım sorunu olmaz ama herkes bekler ve makine daha uzun açık kalır (kredi).
  5. Makineyi büyütmek: saatlik maliyet yaklaşık iki katı; takım kararı gerektirir.
- **Karar:** 1. `/etc/systemd/system/user-.slice.d/50-me48b-cpu.conf` (`CPUAccounting=yes`, `CPUWeight=100`);
  `scripts/setup_vm.sh` 1. adımda kurar. `kim-var` kimin kaç çekirdek kullandığını gösterir.
- **Gerekçe:** Esnek: boş çekirdek boşa gitmez, kalabalıkta herkes eşit pay alır. Uzak masaüstü oturumu da
  `user-<UID>.slice` altında çalışıyor (systemd-cgls ile kontrol edildi), yani oradan açılan simülasyon da adil
  paylaşıma dahil. Ölçüm (2026-12-13, sahte kullanıcı payları ile): bir kişi 2, diğeri 1 simülasyon açınca çift
  açanınki RTF 0.52–0.59'a düştü, tek açanınki 0.82'de kaldı; fazla iş açan kendi payını bölüyor.
- **Sonuçları:** Makine cgroup v1 kullanıyor (`CPUWeight=100` → `cpu.shares=1024`). `systemd-cgtop` bu makinede CPU
  sütununu doldurmuyor; `kim-var` sayacı doğrudan okuyor. Ayar olmadan aynı durumlar ölçülmedi, yani farkın tam
  büyüklüğü bilinmiyor.

### K-023: Aynı anda kaç simülasyon
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Takım (onaylandı)
- **Bağlam:** `CLAUDE.md` "aynı anda tek simülasyon" diyordu, ama üç kişi paralel çalışıyor.
- **Ölçüm** (2026-12-13, test tüneli, penceresiz, K-022 açık; kamera değerleri tek 8 s'lik ölçüm, gürültülü):
  1 simülasyon RTF 0.99, kamera 8.1 Hz; 2 simülasyon RTF ~0.93, kamera 2–3 Hz; 3 simülasyon RTF ~0.75, kamera ~4 Hz.
- **Seçenekler:**
  1. Tek simülasyon: en iyi hız ve güvenilir ölçüm, ama herkes bekler ve makine daha uzun açık kalır.
  2. En fazla 2: LiDAR / SLAM / EKF işleri için RTF 0.93 yeterli; kamera 2–3 Hz'e düşüyor.
  3. Sınır yok (3): bekleme yok, ama her şey ~%25 yavaş ve ölçümler güvenilmez.
  4. Kamerası gerekmeyen kişinin `camera:=false` ile çalışması: yükü azaltabilir (tahmin, ölçülmedi).
- **Karar:** 2. Ek kural: kameraya ya da ölçüme bağlı işler (AprilTag ayarı, robot ışığı testi, RTF ve doğruluk
  ölçümleri, değerlendirme deneyleri) tek başına çalıştırılır ve öncesinde gruba yazılır. Seçenek 4 uygulanmadı.
- **Gerekçe:** İşlerin çoğu kameraya bağlı değil; kameranın düşmesi ise kazazede tespitini doğrudan bozar.
- **Sonuçları:** `CLAUDE.md` kredi kuralları ve `docs/vm.md` güncellendi. Simülasyon başlatmadan önce `kim-var`.
  Ölçümler kısa; final deneylerinden önce tekrar bakılabilir.

### K-024: Kazazedelerin rastgele yerleşimi
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Bağlam:** Deneyler farklı kazazede yerleşimleriyle tekrarlanacak (`docs/plan.md` bölüm 3).
- **Seçenekler:**
  1. Tünelin her yerine rastgele: kutu yolun ortasına gelip geçişi daraltabilir.
  2. Duvar dibine rastgele (duvardan 0.25–0.45 m).
  3. Elle yazılmış sabit konumlar: rastgele değil.
- **Öneri:** 2. `me48b_mission/scripts/place_victims --seed N`; aynı N her zaman aynı yerleri verir. Her dünya için izin
  verilen alanlar bir YAML dosyasında (`me48b_mission/config/victim_areas_test_tunnel.yaml`).
- **Gerekçe:** Yol açık kalır, deney aynen tekrarlanabilir. Mesafeler tahmin, deneyle kontrol edilecek.
- **Sonuçları:** Maden dünyası seçilince onun için de bir alan dosyası gerekir (Yalın, Yusuf ile). Gerçek konumlar
  `~/me48b_results/victims_truth.csv` dosyasına yazılır, sadece değerlendirme için.
- **Düzeltme (2026-12-13):** Boşluk sadece kutunun merkezinden ölçülüyordu; üç kazazedeyle 60 yerleşimin 17'sinde insan,
  kolonla ya da başka bir kazazedeyle birlikte tüneli Husky'ye kapatıyordu (rota planıyla, 0.5 m payla bulundu). Artık
  insan ve sandık ile engeller ya da diğer kazazedeler arasında en az 1.2 m bırakılıyor; 60 yerleşimin hepsinde yol var
  (`test_tour_route.py`). Önceki deneylerin tohumları (4, 24, 6; tek kazazede) aynı yerleri veriyor.

### K-025: Kazazede modeli ve kutunun yüksekliği
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Bağlam:** LiDAR yerden 0.44 m'de yatay ölçüyor (URDF'ten hesap); 0.30 m'lik kutuyu yerde göremez, robot çarpabilir.
  Yerde, oturan insanın (0.73 m) yanında duran kutuyu insan bir yönden tamamen kapatır.
- **Seçenekler:**
  1. Kutu yerde, insanın yanında: en doğal, ama yukarıdaki iki sorun var.
  2. Kutu insanın önünde, yola doğru: her yönden görünür, ama geçişi daraltır ve LiDAR görmez.
  3. Kutu, insanın yanındaki 0.8 m'lik sandığın üstünde: insanın başının üstünden görünür, LiDAR sandığı ve insanı görür.
- **Öneri:** 3 (`me48b_worlds/models/victim_person`). İnsan modeli: OpenRobotics "Rescue Randy Sitting", CC0
  ([Fuel](https://app.gazebosim.org/OpenRobotics/fuel/models/Rescue%20Randy%20Sitting)), 2 MB.
- **Sonuçları:** K-019'daki kutu ve numaralar aynı, sadece yüksekliği değişti. Gazebo'da LiDAR'ın sandığı ve insanı
  gördüğü kontrol edildi (2026-12-13).

### K-026: Robot ışığı
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Seçenekler:** Kameranın üstünde öne bakan tek spot ya da iki yanda iki far (gölgeleri yumuşatır, daha çok işlem
  gücü ister; denenmedi).
- **Öneri:** Tek spot, kameranın 7 cm üstünde, gölgesiz (`me48b_bringup/urdf/me48b_extras.urdf.xacro`).
- **Gerekçe (ölçüm, 2026-12-13, karanlık test tüneli, Yalın'ın Mac'inde Gazebo):** etiket 5 m'de bütün açılarda 20/20
  okundu; ayrıntı `docs/kazazede_tespiti.md` bölüm 2.
- **Sonuçları:** Işık her dünyada açık. Karanlık tünel `test_tunnel_dark.world`. Sanal makinede
  hıza etkisi küçük: ortalama RTF 0.94 → 0.91, kamera 7.1 → 6.8 Hz (`docs/experiments` D-08).

### K-027: gmapping ayarları ve harita gösterimi
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Bağlam:** SLAM için gmapping seçilmişti (K-003). Ayarları ve haritanın nasıl tutulacağı seçilecekti. Ayrıca
  derste geçen, gereksiz hücreleri birleştirerek hesabı azaltan "uyarlamalı hücre ayrıştırma" soruldu.
- **Seçenekler (harita gösterimi):**
  1. Sabit çözünürlüklü ızgara (occupancy grid): gmapping'in kendisi, `move_base` ve `explore_lite` bunu bekliyor.
     Eksisi: bellek ortamın boyuyla büyür (Siegwart §5.5.2, s. 206).
  2. Uyarlamalı hücre ayrıştırma: boş ya da dolu bölgeler büyük hücrede kalır, sadece karışık bölgeler bölünür
     (Siegwart §5.5.2, s. 204–205, Şekil 5.16). gmapping'de yok; kendi SLAM'imizi yazmayı ve haritayı navigasyon için
     tekrar ızgaraya çevirmeyi gerektirir.
- **Karar:** 1. Hesap yükü gmapping'in kendi ayarlarıyla kontrol edilir. Ayarlar `me48b_navigation/config/gmapping.yaml`:
  `delta` 0.05 m, `particles` 30, `map_update_interval` 5 s (üçü de varsayılan ve ders örneği, Lecture 07 slayt 15);
  `maxRange` 30 m (LiDAR'ın menzili); `maxUrange` 15 m (bizim seçimimiz: ışınlar 0.375° aralıklı, 15 m'de ~10 cm =
  2 hücre arayla düşüyor, daha uzağı seyrek; tahmin, maden dünyasında denenecek); başlangıç harita sınırları ±20 m
  (harita gerekirse büyüyor). Diğer bütün ayarlar varsayılan.
- **Gerekçe:** Harita 2D ve küçük: 100 m × 100 m'lik bir maden 5 cm'de ~4 milyon hücre, ~4 MB (tahmin; madenin boyu
  Yusuf'un dünyasına bağlı). gmapping'de her parçacık kendi haritasını taşıdığı için (Lecture 07 slayt 11–12) asıl
  maliyet parçacık sayısı ve tarama sıklığı (slaytlardan akıl yürütme, ölçülmedi). Varsayılanlar kaynak koddan okundu
  (ros-perception/slam_gmapping, melodic-devel, `slam_gmapping.cpp`) ve wiki.ros.org/gmapping ile karşılaştırıldı
  (tarayıcıda okundu): `maxUrange` dışında hepsi aynı (wiki 80, kod `maxRange`; biz açıkça 15 veriyoruz). Wiki'ye
  göre `maxUrange` < sensör menzili <= `maxRange` olursa engel olmayan bölgeler haritada boş görünür; bizde 15 < 30 <= 30.
- **Sonuçları:** SLAM'in konum hatası ground truth node'uyla ölçülür (`frame_id:=map`; K-018). Uzun düz tünellerde
  konum sıçrarsa ilk denenecek ayar `minimumScore` (wiki 50 öneriyor; `docs/plan.md` bölüm 5); işe yaramazsa yedek
  `slam_toolbox` (K-003). Baş aşağı takılı LiDAR için ayar gerekmiyor: gmapping bunu tf'ten anlıyor (wiki).
- **İlk test (2026-12-13, test tüneli, makinede tek simülasyon):** gmapping LiDAR'ın baş aşağı olduğunu kendisi
  algıladı; harita oluştu (800×800 hücre, 5 cm); ilk koldaki duvarlar ve kaya yığını gerçek yerleriyle örtüşüyor.
  slam_gmapping ~0.33 çekirdek kullandı. Sürüş komutla yapıldı ve kusurluydu: yerinde dönüşler komut edilen açıdan
  az döndü (skid-steer kayması), robot çapraz gidip duvara çarptı, tekerlekler boşa döndü. Bu yüzden bu koşunun
  hata sayıları (son konum hatası: EKF 1.06 m, tekerlek 1.16 m, SLAM 0.50 m) çarpışmayı da içeriyor; SLAM'in
  çarpışmadaki kaymayı yarıya indirdiği görülüyor ama temiz bir ölçüm için sürüş tekrarlanmalı.
- **Temiz ölçüm (2026-12-13, test tüneli, tek simülasyon):** robot hedef noktalarla kapalı döngüde sürüldü (sürücü
  yön için gerçek konumu kullandı; EKF ve SLAM kullanmadı): iki kolun sonuna kadar gidip aynı yoldan başlangıca
  döndü, 41.6 m, 132 s, çarpışma ve tekerlek kayması yok. Harita iki kolu ve iki engeli doğru yerinde gösteriyor.

  | Tahmin | Konum hatası RMS | En büyük | Son (yolun %'si) | Son yön hatası |
  |---|---|---|---|---|
  | Sadece tekerlek | 3.60 m | 6.93 m | 6.93 m (%16.7) | −90.5° |
  | EKF (tekerlek + IMU) | 0.19 m | 0.42 m | 0.30 m (%0.7) | −0.1° |
  | SLAM (gmapping) | 0.12 m | 0.32 m | 0.03 m (%0.1) | −0.1° |

  slam_gmapping ~0.36 çekirdek. Sonuç: test tünelinde ayarlar yeterli; maden dünyasında tekrar denenecek.

### K-028: Ekran koruyucu animasyonu kapalı
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Bağlam:** Uzak masaüstü oturumları boşta kalınca xscreensaver animasyon açıyor (mod `random`, 10 dakikada bir).
  Ölçümlerde bir animasyon tek başına işlemcinin ~%14–33'ünü kullandı (`kayra` hesabında `ripples`, `yusuf` hesabında `tessellimage`);
  bu, simülasyonların payından gidiyordu (K-022, K-023).
- **Seçenekler:**
  1. xscreensaver paketini kaldırmak: `setup_vm.sh`'e göre XFCE'nin kendi kilit ekranı CRD ile çalışmadığı için
     xscreensaver kurulmuştu; kaldırınca XFCE başka bir kilit programı deneyip oturumu bozabilir (tahmin, denenmedi).
  2. Otomatik başlatmayı kapatmak (`/etc/xdg/autostart/xscreensaver.desktop`): aynı risk.
  3. Sistem varsayılanında modu `off` yapmak (`/etc/X11/app-defaults/XScreenSaver`): program açık kalır ama hiç
     animasyon başlatmaz; kimsenin ev klasörüne dokunulmaz.
- **Karar:** 3. `setup_vm.sh` 6. adımda yapar; makineye 2026-12-13'te uygulandı.
- **Sonuçları:** `yusuf` hesabının oturumunda hemen etkili oldu (yeniden başlatıldı). `kayra` ve `yalin` hesaplarının açık oturumları yeni
  ayarı bir sonraki uzak masaüstü oturumunda (ör. makine yeniden açılınca) alır. Kişisel `~/.xscreensaver` dosyası
  olan bu ayarı ezer. Ekran kilidi zaten kapalıydı (`*lock: False`); uzak masaüstüne giriş CRD PIN'iyle korunuyor.

### K-029: Kameranın yanda kaçırdığı kazazedeler
- **Tarih:** 2026-12-13 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Bağlam:** Kamera sadece öne, 60° bakıyor. Tek yönlü turda 9 kazazedenin 3'ü hiç görüş alanına girmedi (D-09).
- **Seçenekler:**
  1. Girişe dönerken de aramak: ek süre ve donanım yok; robot aynı yoldan dönmezse eksik kalır.
  2. Belli yerlerde durup bir tur dönmek: hesapta hepsini görüyor, ama süre alır.
  3. Daha geniş açılı kamera ya da yan kameralar: aynı çözünürlükte etiket daha az piksel kaplar; ek kamera işlemciyi
     yorar (denenmedi).
- **Karar:** 1; kavşaklarda ve tünel sonlarında ayrıca 2.
- **Gerekçe (ölçüm, 2026-12-13):** Gidiş-dönüş turlarında 9/9 bulundu (D-10, D-11, D-12). Hesapta 180 kazazedenin sadece
  giderken 48-49'u, gidiş-dönüşte rotaya göre 0-3'ü görünmüyor.
- **Sonuçları:** Görev durum makinesi dönüşte tespiti kapatmamalı. Maden dünyasında yeniden denenecek.

### K-030: move_base ayarları ve dönüş filtresi
- **Tarih:** 2026-12-14 · **Durum:** Kabul edildi, filtre hariç (D-17 ve D-20: filtresiz) · **Kim:** Yalın
- **Bağlam:** K-003'te `move_base` + DWA seçilmişti, ayarlar yoktu. D-13 ve D-15'e göre ilerlerken dönmek SLAM hatasını artırıyor.
  DWA hızı (v, ω) çiftlerinden seçer ve hızlı ilerlemeyi ödüllendirir (Siegwart, 1. baskı, §6.2.2.5, s. 282-284); ikisinin
  birlikte büyük olmasını sınırlayan bir ayarı yok (kurulu `dwa_local_planner` parametre listesi).
- **Seçenekler:**
  1. Sadece DWA: ek kod yok; ilerlerken döner.
  2. DWA'nın çıkışına filtre: 0.1 rad/s'e kadar dokunmaz, 0.3 rad/s'den sonra ilerlemeyi durdurur, arada orantılı yavaşlatır.
     Küçük ve testli; ama DWA'nın hesapladığı yay ile gerçek hareket biraz farklı olur.
  3. Düşük `max_vel_theta`: yerinde dönüşü de yavaşlatır; 0.3 rad/s altında Husky'nin dönüp dönmediği denenmedi.
  4. TEB (derste var): daha çok ayar ister; K-003'te DWA seçildi.
- **Öneri:** 2. Ayarlar `me48b_navigation/config/move_base/` içinde, her değerin kaynağı yanında. Temel, Husky'nin resmi ayarları
  (`husky_navigation`, `noetic-devel`); tahmin olanlar "tahmin" diye işaretli.
- **Sonuçları:** Hedef göndermek için: `sim.launch`, `slam.launch`, `move_base.launch`. 2D LiDAR yerden 0.44 m'yi görür; yatan
  bacak gibi alçak şeyleri görmez, yani haritada da costmap'te de yoklar.
- **Deneylerden sonra değişenler (`planners.yaml`):** yol bulucu `navfn` yerine `global_planner` (`navfn` bazen boş yol veriyordu, D-21, D-22);
  ulaşılamayan hedeften çabuk vazgeçme ve kurtarma dönüşünün kaldırılması (D-24, D-25); dönüş filtresi görevde kapalı.

### K-031: Alçak lazer
- **Tarih:** 2026-12-14 · **Durum:** Kabul edildi (robot modelini etkiliyor) · **Kim:** Yalın
- **Bağlam:** Ana LiDAR yerden 0.44 m'yi görüyor; oturan kişinin bacakları (en çok 0.15-0.25 m yükseklikte) haritada yok, robot üstlerine
  çıkıyordu (D-17).
- **Seçenekler:** (1) ön tampona, 0.17 m'ye küçük bir 2D lazer; (2) kişilerden uzak durmak için sadece payı büyütmek; (3) kazazedenin bilinen
  konumunun çevresini kapatmak: sadece etiket okunduktan sonra işe yarar.
- **Öneri:** 1. Sadece costmap'lere girer, SLAM'e girmez. `sim.launch low_laser:=true` ile açılır; `mission.launch` açar.
- **Sonuçları:** Temas azaldı ama bitmedi: lazer ±86° gördüğü için ön köşeler kör nokta (D-28'deki çizim, D-30).

### K-032: Keşifte hazır `explore_lite` yerine kendi programımız
- **Tarih:** 2026-12-14 · **Durum:** Kabul edildi (2026-12-14, D-41'den sonra; K-003'ün keşif kısmını değiştirir) · **Kim:** Kayra
- **Bağlam:** K-003'te keşif için hazır paket `explore_lite` seçilmişti: bilinen boş alanla bilinmeyenin sınırına (frontier) gider (Yamauchi 1997,
  doi.org/10.1109/CIRA.1997.613851; [wiki.ros.org/explore_lite](http://wiki.ros.org/explore_lite)). Önce onu denedik ve 82 tur boyunca
  etrafını düzelttik (D-24...D-31, 2026-12-14).
- **Neler düzeldi:** yol bulucunun hatası (D-22), ulaşılamayan hedeften çabuk vazgeçme (D-25), sıkışınca geri çıkma (D-26, D-28), robotun
  sığmadığı yerleri haritada kapatma (D-30). Son 42 turun 42'sinde robot girişe döndü.
- **Neler düzelmedi** (dışarıdan ayarla düzeltilemiyor, paketin çalışma biçiminden geliyor; kaynak kodu `explore.cpp`, `frontier_search.cpp`,
  github.com/hrnr/m-explore, `712bdd4`):
  1. **Kamerayı bilmiyor.** Sadece haritaya bakıyor. Lazer 15 m'yi haritalıyor, etiket 5 m'den okunuyor (D-04): lazerin uzaktan gördüğü yer
     "bitti" sayılıyor, kamera oraya hiç bakmamış oluyor. Son 42 turda 126 kazazedenin 99'u (%79) bulundu. D-30 ve D-31'de bulunamayan 17
     kazazedenin 8'i kameranın önüne hiç gelmedi, 5'i sadece 2-4 s geldi.
  2. **Hedefi sınırın ağırlık merkezi.** Merkez duvarın içine ya da robotun sığmadığı yere düşebiliyor.
  3. **Gidemediği hedefi kalıcı siliyor** (`frontier_blacklist_`). Robot geçici olarak sıkışınca açık tünel de siliniyor. 82 turun 10'unda
     robot zeminin %80'inden azını gördü; bunların 9'unda "keşif bitti" deyip girişe döndü, yani görev başarılı görünüyor ama eksik.
- **Seçenekler:**
  1. `explore_lite`'ı etrafına ekler yaparak kullanmak: 2 için harita, 3 için yeniden başlatma denendi, yetmedi; 1 için paketin içi değişmeli.
  2. Paketin kaynak kodunu değiştirmek (BSD lisansı izin veriyor): C++ kodunun bakımı bize kalır, her makinede derlenmesi gerekir.
  3. Kendi küçük programımız (Python, `me48b_mission`): üç sorunu baştan çözer; yazması, testi ve bakımı bize ait.
- **Öneri:** 3. Yöntem "sıradaki en iyi bakış noktası" (next-best-view): robotun gidebildiği noktalar arasından g(q) = A(q)·e^(−λL(q)) puanı en
  yüksek olan seçilir. A(q): o noktadan görülecek yeni alan, L(q): oraya yolun uzunluğu (González-Baños ve Latombe, "Navigation Strategies for
  Exploring Indoor Environments", IJRR 21(10-11), 2002, bölüm 4.3, denklem 1; ai.stanford.edu/~latombe/cs326/2002/nbv.pdf).
  **Bizim farkımız:** A(q) lazerin değil **kameranın** göreceği yeni alandır (60°, 4 m); böylece kameranın bakmadığı yer bitmiş sayılmaz.
- **Sonuçları:** `mission_manager`'ın eve dönme ve geri çıkma kısmı aynen kalır. Turların uzaması bekleniyor (tahmin). `explore_lite` karşılaştırma
  için `exploration.launch explorer:=explore_lite` ile çalışmaya devam eder. Kendi programımız daha iyi çıkmazsa `explore_lite`'ta kalınır.
- **İlk karşılaştırma (D-32, D-33; aynı 12 yeni yerleşim):** kendi programımız 36/36, `explore_lite` 35/36 kazazede buldu; kamera zeminin %95-99'unu, `explore_lite`
  ile %71-97'sini gördü. Ama kendi programımız yaklaşık 1.7 kat uzun sürdü ve bir turda (eve dönüşte) bir kazazedenin bacağına çıkıldı. `explore_lite` bu
  yerleşimlerde önceki turlardan (%79) çok daha iyiydi: yukarıdaki 1. gerekçe raporda bu sayıyla birlikte verilmeli. Karar D-34 ve D-35'e kaldı.
- **Son karşılaştırma (D-38, D-39; 10 yeni yerleşim, düzeltilmiş programlar):** kendi programımız 29/30 kazazede, hazır program 26/30; süre 1.47 kat. Deneyden
  önce yazdığımız kural süreyi 1.4 ile sınırlıyordu: **kendi programımız kuralı geçmedi.** Aradaki fark bir turdaki takılma hatasından geliyor (hata
  sonra düzeltildi). D-37'de ise hazır program 18/18, bizimki 16/18 (aynı hata). Maden dünyasındaki D-41 iki programı bir kez daha yan yana ölçüyor.
- **Son karar (D-41'den sonra): kendi programımız.** Önceden yazdığımız kural (süre en çok 1.4 kat) hazır programı seçiyordu; bu sonuç değişmedi ve raporda
  öyle yazılır. Değişen, hedef: final şartı "100 kazazedenin 100'ü" oldu (K-037), süre şart değil. Madende iki program da turlardaki herkesi
  buldu (30/30 ve 25/25). Ama robotun gerçek yolundan 300 rastgele oturma yeri için hesaplayınca etiketin kameraya hiç girmeyeceği yerler `explore_lite`
  yolunda %6-11, bizimkinde %0.0-0.2 (`gorulen_yer_mesafeler.py`, D-41): 100 kişide 6-11 kayba karşı 0-1. Bedeli: 1.7 kat süre (1298'e karşı 748 s).
  Süre önemliyse (ör. canlı demo) `mission.launch explorer:=explore_lite` kullanılabilir.
- **Duvar kontrolü (2026-12-14):** D-36'nın 91. yerleşiminde zeminin %96'sı görülmüş, bir kişi kalan köşede kaçmıştı. Artık zemin bitince kameranın hiç
  görmediği duvar parçalarına da bakılır (`view_planner.py next_wall_goal`; kendi eklememiz, kaynağı yok).
  Gazebo'suz benzetimde (`duvar_benzetim.py`, maden, 9 yerleşim, 45 kazazede) kameranın önüne hiç gelmeyen kişi 4'ten 0'a indi; yol 289 m'den 441 m'ye çıktı.
  Gazebo'daki denemesi D-44.

### K-033: Final deneylerinin dünyası: gerçek maden biçimli tünelin bir parçası

- **Tarih:** 2026-12-14 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Karar:** `mine_dark.world`. Duvarlar ve zemin LTU-RAI'nin açık kaynak mağara modelinden (`cave_world.obj`, MIT lisansı,
  github.com/LTU-RAI/gazebo_cave_world, `62ed2f3`) kesilen bir parçadır. Kesilen ağızlar kaya yığınıyla (göçük) kapatıldı, tünellere 6 kaya yığını
  eklendi. Hepsini `me48b_worlds/scripts/make_mine.py` üretir; model 0.3 MB olduğu için depoda durur, indirme gerekmez.
- **Özellikleri:** 524 m² zemin, yaklaşık 39 x 35 m, 4 kavşak, bir halka, çıkmazlar; zemin düz (ölçüldü: %0.3'ü 5 cm'den yüksek). Moodle'a
  verdiğimiz öneriye (dar geçit, kavşak, çıkmaz, göçük, karanlık) uyuyor; "yer yer bozuk zemin" için aynı madenin tümsekli sürümü var
  (`mine_uneven_dark.world`, D-42). 5 kazazede (her turda rastgele).
- **Seçenekler:**
  1. Kendi yaptığımız tünel ve mağara: basit, ama duvarları düz; "gerçek maden" demek zor.
  2. LTU modelinin tamamı: 2150 m²; bir tur saatler sürer, deney tekrarı yapılamaz.
  3. LTU modelinden bir parça (seçilen).
- **Neden 3:** Gerçekçi biçim, tur başına makul süre. Eski dünyalar geliştirme ve ayar için kalır; bu dünyada hiçbir ayar yapılmamıştı, yani sonuç dürüst
  bir sınavdır. Bu dünyada ayar değiştirirsek final değerlendirmesi yine hiç kullanılmamış yerleşimlerde yapılır.

### K-034: Düzeltilmiş Husky tekerlek modeli

- **Tarih:** 2026-12-14 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Karar:** Görevde `me48b_bringup/urdf/me48b_husky.urdf.xacro` kullanılır: Husky'nin kendi modeli, tek farkla: tekerleğin sürtünme yönü dingile
  bağlı ve yana sürtünme 0.3. Buna uygun `wheel_multiplier` 1.2.
- **Neden:** Asıl modelde robot sürdükten sonra yerinde dönüş komutunun ortalama 0.89'unu, 0.38 standart sapmayla yapıyordu; düzeltilmişte 54 ölçümün
  hepsi 1.00-1.08 (D-18). Asıl sebep simülasyondaki sürtünme ayarı; gerçek Husky'yi temsil ettiği iddia edilmez.
- **Seçenekler:** (1) asıl model ve yavaş dönüş; (2) temas sertliğini değiştirmek (daha kötü çıktı, D-18); (3) sürtünme yönü + yana sürtünme (seçilen).
- **Sonuçları:** D-20'den beri bütün keşif deneyleri bu modelle yapıldı. Model dosyası Clearpath'ten (BSD) kopyadır, lisans metni içindedir.

### K-035: Final dünyasında rampa yok

- **Tarih:** 2026-12-14 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Karar:** Final dünyası düz zeminli; en çok 5 cm'lik tümsekler eklenebilir (D-42'ye göre). 5° ve üstü rampa kullanılmaz.
- **Neden:** Robot 15°'ye çıkabiliyor, ama yatay bakan 2D LiDAR rampayı duvar görüyor: keşif 6 turun hiçbirinde tümseği aşamadı, rampaya çıkınca harita
  3-6 m kaydı (D-40).
- **Seçenekler:** (1) 3D LiDAR ve 3D haritalama: doğru çözüm, ama bir haftaya sığmaz; (2) eğikken lazeri yok saymak: küçük tümseklere yarayabilir (D-42),
  rampanın karşıdan duvar görünmesini çözmez; (3) rampasız dünya (seçilen). Raporda sınır olarak yazılacak.
### K-038: Claude'un bulut oturumu için servis hesabı ve IAP ile SSH
- **Tarih:** 2026-12-14 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Bağlam:** Yusuf, laptopu kapalıyken telefondan Claude'un bulut oturumuyla çalışmak istiyor: makineyi açıp kapatmak,
  SSH ile bağlanıp simülasyon başlatmak. Bulut oturumunun kapsayıcısı geçici olduğu için `gcloud auth login` her seferinde
  kaybolur; Yusuf'un kendi bilgisayarını (Remote Control) bağlamak istenmedi.
- **Seçenekler:**
  1. Her oturumda `gcloud auth login`: tarayıcıdaki kodun sohbete yapıştırılması gerekir, kapsayıcı sıfırlanınca gider.
  2. Yusuf'un bilgisayarını Remote Control ile bağlamak: laptop açık olmalı; istenmedi.
  3. Ayrı, yetkisi kısıtlı bir servis hesabı; anahtarı Claude ortamının ayarlarında (`GCP_SA_KEY_B64`, base64) saklanır.
- **Karar:** 3. Hesap `claude-agent@me48b-project.iam.gserviceaccount.com`. Roller: `compute.instanceAdmin.v1` (makineyi
  açma/kapatma, SSH anahtarı ekleme), `iap.tunnelResourceAccessor` (IAP tüneli), `iam.serviceAccountUser`. Faturalama ve
  IAM yetkisi yok. Makineye `gcloud compute ssh yusuf@me48b-sim --tunnel-through-iap` ile bağlanılır.
- **Numara:** İlk yazıldığında K-034'tü; `yalin/exploration` dalında K-030–K-037 kullanıldığı için K-038 yapıldı.
- **Yapılanlar (2026-12-14):** Hesap oluşturuldu (Yusuf). `allow-iap-ssh` güvenlik duvarı kuralı: yalnız Google IAP aralığı
  35.235.240.0/20'den tcp:22. Makinede `enable-oslogin=FALSE` (SSH anahtarları metadata'dan; `docs/vm.md`'deki
  `gcloud compute ssh <isim>@me48b-sim` yöntemi). Roller Editor yetkisiyle verilemedi; proje sahibinin hesabından verildi.
- **Doğrulama (2026-12-14):** Claude'un bulut oturumundan servis hesabıyla makine listelendi, IAP üzerinden `yusuf` olarak
  bağlanıp `kim-var` çalıştırıldı (SSH anahtarı proje metadata'sına 1 günlük süreyle eklendi: `--ssh-key-expire-after=1d`).
  Roller IAM'den okunamadı (Cloud Resource Manager API kapalı); yetkiler işlevsel olarak doğrulandı. Bulut ortamında iki
  not: ortam `CLOUDSDK_AUTH_ACCESS_TOKEN` yer tutucusu koyuyor, gcloud komutları `env -u CLOUDSDK_AUTH_ACCESS_TOKEN` ile
  çalıştırılmalı; `gcloud compute ssh` için `openssh-client` kurulmalı.
- **Sonuçları:** Claude da CLAUDE.md'deki kredi kurallarına uyar: durdurmadan önce `kim-var`, makineyi büyütmez. Hesap
  artık gerekmezse silinir (`gcloud iam service-accounts delete ...`) ve anahtar ortam ayarlarından kaldırılır.

### K-036: Ana lazerin gürültüsü veri sayfasındaki gibi 12 mm

- **Tarih:** 2026-12-14 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Karar:** SICK LMS111'in gürültüsü 1 mm yerine 12 mm standart sapma (`sim.launch laser_noise`, `me48b_sick_lms1xx.urdf.xacro`). Diğer sensörler olduğu
  gibi: kamera 0.007, alçak lazer 5 mm, IMU Husky modelindeki değerler (hepsinde gürültü zaten vardı).
- **Neden:** Üreticinin veri sayfası istatistiksel hatayı 12 mm, sistematik hatayı ±30 mm veriyor
  (https://www.sick.com/media/pdf/2/42/842/dataSheet_LMS111-10100_1041114_tr.pdf); `lms1xx` paketindeki 1 mm fazla iyimser.
- **Seçenekler:** (1) 1 mm kalsın; (2) 12 mm (seçilen); (3) sistematik hatayı da eklemek: her cihazda sabit bir kayma olduğu için simülasyonda tek değer
  seçmek keyfi olurdu, eklenmedi ve raporda söylenir.
- **Sonuçları:** D-44'e kadarki deneyler 1 mm ile yapıldı. Final değerlendirmesi 12 mm ile.

### K-037: Final sınavının geçme şartları

- **Tarih:** 2026-12-14 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Karar:** Kod donduktan sonra madende, hiç kullanılmamış 20 yerleşimde 20 tur (100 kazazede), müdahale yok. Başlayan her tur sayılır. Geçme şartları:
  en az 19 tur girişte biter; **100 kazazedenin 100'ü bulunur** (ilk öneri 90'dı, 100'e çıkarıldı); ortalama yatay hata en çok 0.30 m; en çok 1 turda bir kişiye dokunulur; her turda harita ve
  rapor yazılır. Ölçen program: `evaluate_runs`.
- **Neden:** Şart deneyden önce yazılmazsa sonuca göre şart seçilebilir. Sayılar bizim seçimimiz, dersin şartı değil.
- **Sonuçları:** Geçemezsek sebep düzeltilir ve yeni yerleşimlerle tekrarlanır; ilk sonuç da raporda yazılır.
- **İlk deneme (D-45, 2026-12-15): geçemedi.** 19/20 girişte bitti, **99/100** kazazede, ortalama hata 0.10 m, dokunma 0, her turda harita ve rapor.
  Tek kayıp tur 105: robot geri giderken duvara girdi ve 29 dakika orada kaldı. Düzeltme D-47; ikinci deneme D-48 (yerleşim 121-140).
- **İkinci deneme (D-48, 2026-12-15): geçti.** 20/20 girişte bitti, **100/100** kazazede, ortalama hata 0.106 m (en kötü 0.30 m), dokunma 0
  (tur 136'da 1 mm yaklaştı), her turda harita ve rapor. Sınav kodu: `yalin/exploration` `5b885fa`. Bu koddan sonra robota eklenen her özellik
  sınavın tekrarını gerektirir.

### K-039: Rampa ayırıcı ve geri sürüş denendi, sınav koduna alınmadı

- **Tarih:** 2026-12-15 · **Durum:** Kabul edildi · **Kim:** Yusuf (rampa), Kayra (geri sürüş)
- **Karar:** Ön tamponda 0.30 m'de ikinci, arkada üç küçük lazer (`more_lasers`), rampayı duvardan ayıran filtre (`slopes`, `slope_filter`) ve
  DWA'ya geri sürüş izni (`reverse`) depoda kalır ama **varsayılan olarak kapalı**; sınavı geçen ayarlar (D-48) değişmez.
- **Seçenekler:** (a) sınav ayarına almak ve sınavı tekrarlamak, (b) kapalı tutup raporda ayrı deney olarak yazmak.
- **Neden (b):** Geri sürüşte kazanç yok: 4/4 eve döndü ama turlar ortalamada %13 uzun (D-49). Rampa ayırıcı sahte duvarı kaldırıyor, ama tümsekten
  sonra konum 0.7-4 m kayıyor ve robot süresinde dönemiyor (D-46); final dünyasında rampa yok (K-035). İkisi de 20 turluk sınavın tekrarını gerektirirdi.
- **Sonuçları:** `sim.launch more_lasers:=true`, `slam.launch slopes:=true`, `move_base.launch slopes:=true reverse:=true` ile açılır.

### K-040: KPI tablosu, duvar teması ölçüsü ve 1.4 kat eşiği
- **Tarih:** 2026-12-19 · **Durum:** Kabul edildi · **Kim:** Kayra
- **Bağlam:** Hocanın duyurusu (11 Aralık) raporda "problem and KPIs" ve "results measured against your KPIs" istiyor. Raporda KPI'lar
  dağınıktı; `docs/plan.md` bölüm 3'teki "çarpışma sayısı" hiç ölçülmemişti (`evaluate_runs` yalnız kişiye dokunmayı ölçüyor).
- **Karar:**
  1. Rapora KPI tablosu (Tablo "Key performance indicators"): KPI, hedef, hedefin dayanağı, sonuç, tuttu mu. Hedefler deneyden önce yazılanlar
     (K-037 ve D-38/D-39); hedefi olmayanlar yalnız raporlanır. Hedef konmayan ölçülere sonradan hedef konmadı.
  2. Konum hatası hedefinin (0.30 m) dayanağı olarak DARPA SubT kuralı: bildirim türü doğru ve konumu gerçeğe en çok 5 m (Öklid) ise geçerli
     (Competition Rules, Final Event, Rev. 1, 25 Mayıs 2021, s. 32; PDF'ten okundu).
  3. Duvar teması: `docs/experiments/duvar_temasi.py` (gerçek yol + Husky çarpışma kutuları + madenin çarpışma mesh'i, açıklık en çok 2 cm =
     temas). Doğruluğu Gazebo'nun kendi temas kaydıyla ölçüldü (D-51).
  4. Keşif hızı eşiği 1.4 kat olarak kalır, sonuç 1.47 kat ("tutmadı"). 1.5'e çekmek önerildi; yapılmadı.
- **Neden (4):** Eşik D-38/D-39'dan önce yazıldı. Sonucu görüp eşiği değiştirmek sonuca göre şart seçmek olur (K-037'deki gerekçenin aynısı);
  deney kayıtlarında ve git geçmişinde eski eşik görünür. 1.4'ün yazılı bir gerekçesi yoktu: raporda "our choice" olarak yazılı.
- **Sonuçları:** Son testte (D-48) 20 görevde duvar ya da kaya teması 0, en yakın 5.9 cm; ilk denemede (D-45) 2 görevde 3 kısa temas (D-52).
- **Ek (2026-12-19):** Hedefi olmayan KPI'lar için tabloya "Literature (added afterwards)" sütunu eklendi. Sonuçlardan sonra bulunduğu
  için hedef değil, yalnız karşılaştırma: DARPA SubT 60 dk görev ve 5 m (Rules, Final Event, Rev. 1, s. 24, 30, 32); BARN Challenge'da çarpışmasız
  başarı (Xiao vd. 2022, doi.org/10.1109/MRA.2022.3213466); Gazebo'da gmapping ortalama konum hatası 0.18-0.75 m ve harita uzaklığı 11-18 cm
  (Trejos vd. 2022, doi.org/10.3390/s22186903, Tablo 11-12, makaleden okundu); explore_lite ile %93-99.9 kapsama (github.com/RuthiKode/
  autonomous_rescue_robot). Ölçüler birebir aynı değil (ör. ortalama ve RMS hata); raporda yazılı.

### K-041: Rapordaki ROS node grafiği
- **Tarih:** 2026-12-19 · **Durum:** Kabul edildi · **Kim:** Kayra
- **Bağlam:** Hocanın duyurusu (11 Aralık) raporda sistemin ROS node grafiğini istiyor; raporda yoktu.
- **Seçenekler:** (a) Görev çalışırken `rqt_graph` ekran görüntüsü; (b) launch dosyalarından ve koddaki publisher/subscriber'lardan
  Graphviz ile elle çizmek.
- **Karar:** (b). Kaynak `report/figures/node_graph.dot`, şekil `node_graph.pdf` (`dot -Tpdf node_graph.dot -o node_graph.pdf`).
  `mission.launch` varsayılan ayarları çizildi (turn_filter kapalı: move_base doğrudan `/cmd_vel`'e yazıyor). TF, `/rosout`, `/clock`,
  twist_mux'un elle sürüş girişleri çizilmedi, şekil altı yazısında belirtildi. Gazebo iki kez çizildi (üstte sensörler, altta tekerlek
  kontrolcüsü), hız komutu yukarı dönmesin diye.
- **Neden:** rqt_graph `/rosout`, `/tf`, `/clock` ve hata ayıklama topic'lerini de gösteriyor; iki sütunluk sayfada okunmuyor. Elle çizim
  koddan çıkarıldı, ama çalışan bir görevle (`rosnode info`) karşılaştırılmadı.
- **Sonuçları:** Rapor 5 sayfadan 6 sayfaya çıktı (sınır 10). Node ya da topic adı değişirse `.dot` dosyası da güncellenmeli.

### K-042: Proje lisansı ve paket sorumluları
- **Tarih:** 2026-12-19 · **Durum:** Kabul edildi · **Kim:** Yusuf
- **Bağlam:** Dört `package.xml`'de `<license>TODO</license>` ve `none@example.com` duruyordu ("Bekleyen kararlar"daki lisans sorusu);
  kod incelemesinde yarım görünüyordu.
- **Seçenekler:** BSD-3-Clause, MIT, Apache-2.0. Üçü de kullanıma ve değiştirmeye izin veriyor, ad korunuyor, sorumluluk reddi var.
- **Karar:** BSD-3-Clause; metni kök dizinde `LICENSE`. Her paketin sorumlusu (`maintainer`) üç takım üyesi, okul e-postalarıyla.
- **Neden:** ROS paketlerinde en yaygın lisans; kullandığımız Husky paketleri de BSD. Ders projesi için seçenekler arasında pratik fark yok.

### K-043: Final sunumunda canlı demo yok
- **Tarih:** 2026-12-19 · **Durum:** Kabul edildi · **Kim:** Yalın
- **Bağlam:** Ders programında (ME48B01, 14. hafta) "Live simulation evaluation, code review, demos" yazıyor; hocanın 11 Aralık duyurusu ise
  yalnız rapor (en çok 10 sayfa), kod deposu ve 15 dakikalık sunum istiyor. Demonun nerede çalışacağı "Bekleyen kararlar"daydı.
- **Karar:** Canlı demo yapılmaz; sunum slaytlarla yapılır. "Bekleyen kararlar"daki demo sorusu kapandı.
- **Neden:** Hocanın duyurusu daha yeni ve teslimleri tek tek sayıyor; canlı demo içinde yok. Madende bir görev ~33 dk sürüyor, 15 dakikalık
  sunuma sığmıyor.

### K-044: İş paylaşımının düzeltilmesi
- **Tarih:** 2026-12-21 · **Durum:** Kabul edildi (K-016'nın yerine geçer) · **Kim:** Takım (Yusuf bildirdi)
- **Bağlam:** Google Cloud makinesinde kullanıcılar yanlışlıkla karıştı, takım üyeleri birbirinin kullanıcısından girip çalıştı; kayıtlarda
  işler birbirine karıştı.
- **Karar:** Geçerli iş paylaşımı `TODO.md`'nin başındaki "İş paylaşımı" bölümüdür. TODO sorumluları, bu dosyadaki "Kim" alanları ve
  raporun "Contributions" bölümü buna göre düzeltildi.
- **Sonuçları:** Git geçmişi, dal adları ve ham deney kayıtları değiştirilmedi; oradaki adlar bu paylaşımdan farklı olabilir. Değişen "Kim"
  alanlarının eski hali: K-009 Yusuf; K-010 Yusuf; K-013 Yusuf; K-027 Yusuf; K-032 Yalın; K-033 Yalın (Kayra'nın satırını devraldı); K-035 Yalın; K-036 Yalın (Yusuf'tan devralındı); K-037 Yalın; K-039 Yalın; K-040 Yusuf; K-041 Yusuf.
- **Düzeltme (2026-12-21, Kayra):** Metin aralarında kalan adlar da raporun "Contributions" bölümüne göre düzeltildi. Eski halleri:
  K-020 "karartılmalı (Kayra)"; K-024 "(Yalın, Kayra ile)"; K-027 "Kayra'nın dünyası"; K-031 "Yusuf beklenmedi"; K-034 "Yusuf'un
  satırını etkiliyor; ... beklenmedi"; K-032 ve K-037 "100 kazazede" şartını Yalın istedi; K-038 rolleri "proje sahibi Yalın verdi";
  K-043 Kim: Yusuf; deney kayıtlarında D-19 "Yalın'ın isteği", D-37 "Kayra da fark etmişti". Makine ölçümlerindeki adlar (K-028, D-02,
  D-07) Linux hesabı olarak yazıldı: hesabı o sırada kimin kullandığı bilinmiyor.

## Bekleyen kararlar

- Şu an yok.
