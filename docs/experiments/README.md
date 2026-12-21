# Deney kayıtları

Yapılan her deney burada kalıcı olarak tutulur: ne denendi, ne bekleniyordu, hangi ayarlarla, ne çıktı. Amaç, raporu
yazarken her sayının nereden geldiğini gösterebilmek ve deneyi aynen tekrarlayabilmek.

## Kurallar

1. Her deneyin bir numarası (D-01, D-02, ...) ve bu klasörde kendi alt klasörü vardır.
2. **Beklentiler deneyden önce yazılır.** Sonradan değiştirilmez; tutmadıysa "Sonuç"ta söylenir.
3. Ham veri (CSV), görüntüler, çıktılar ve kullanılan script'ler alt klasöre konur; geçici klasörde bırakılmaz.
4. Başarısız ya da boş çıkan denemeler de yazılır.
5. Büyük dosyalar (rosbag, video) git'e girmez; Drive'a konur ve bağlantısı yazılır.

## Sorumlular

İş paylaşımı `TODO.md`'nin başındadır (K-044). Ham kayıtlardaki kullanıcı adları ve commit'ler bundan farklı olabilir.

| Sorumlu | Deneyler |
|---|---|
| Yusuf (12) | D-06, D-19, D-40, D-41, D-42, D-45, D-46, D-47, D-48, D-50, D-51, D-52 |
| Yalın (21) | D-01–D-05, D-07–D-18, D-20–D-23 |
| Kayra (19) | D-24–D-39, D-43, D-44, D-49 |

## Özet

| No | Deney | Nerede | Tarih | Sonuç |
|---|---|---|---|---|
| D-01 | Etiket okuma, hesaplanan görüntüler | Mac, Gazebo'suz | 2026-12-13 | 10 m'ye kadar okundu; bazı konumlarda 12-16 m hata |
| D-02 | Etiket okuma, aydınlık tünel | Sanal makine | 2026-12-13 | 3 m'ye kadar; 5 m tutmadı (etiket gölgede) |
| D-03 | Tanıma ve konum programı, sahte kamera | Mac, Gazebo'suz | 2026-12-13 | Hata 2 mm |
| D-04 | Etiket okuma, karanlık tünel, robot ışığı | Mac, Gazebo | 2026-12-13 | **5 m'de bütün açılarda 20/20** |
| D-05 | Sürüş sırasında kazazede konumu | Mac, Gazebo | 2026-12-13 | Hata 6 cm, bir kez sayıldı |
| D-06 | Deney script'inin ilk denemesi | Mac, Gazebo | 2026-12-13 | Çalıştı; D-04 ve D-05 tekrarlandı |
| D-07 | D-04 ve D-05'in sanal makinede tekrarı | Sanal makine | 2026-12-13 | Tanıma ve konum beklentileri tuttu; **hız beklentisi tutmadı** (RTF 0.55, makine doluydu) |
| D-08 | Robot ışığı simülasyonu yavaşlatıyor mu? | Sanal makine | 2026-12-13 | Ortalama fark küçük (RTF 0.94 → 0.91); D-07'deki yavaşlığın sebebi ışık değil |
| D-09 | Üç kazazede, bütün tünel boyunca tur | Mac, Gazebo | 2026-12-13 | **Beklenti tutmadı:** 9 kazazededen 6'sı bulundu; ikinci kolda hata 0.62-0.99 m (odometri kayması) |
| D-10 | Üç kazazede, gidiş-dönüş | Mac, Gazebo | 2026-12-13 | **9/9 bulundu**; bir kazazedenin iyi konumu dönüşte bozuldu (kod hatası, düzeltildi) |
| D-11 | D-10'un düzeltilmiş kodla tekrarı | Mac, Gazebo | 2026-12-13 | Konumlar korundu, 9/9 bulundu; ama **3. turda robot köşeye takıldı** (test rotası duvara çok yakın) |
| D-12 | D-11, rota tünelin ortasından | Mac, Gazebo | 2026-12-13 | 9/9 bulundu, robot hiçbir yere takılmadı; **hata yine 0.17-1.18 m**: odometri yolu %6-9 kısa ölçüyor |
| D-13 | D-12, konumlar SLAM haritasında (`map`) | Mac, Gazebo | 2026-12-13 | 9/9 bulundu; ortalama hata 0.95 m'den (`odom`) 0.40 m'ye (`map`) indi, ama **0.4 m beklentisi tutmadı** (en büyük 0.61 m) |
| D-14 | D-13'ün sanal makinede tekrarı | Sanal makine | 2026-12-13 | 9/9 bulundu; ortalama hata `map` 0.31 m, `odom` 0.94 m. **Hata Mac'ten gelmiyor**, kıvrılarak sürüşte oluşuyor |
| D-15 | D-13, kıvrılmadan: önce yerinde dön, sonra düz git | Mac, Gazebo | 2026-12-13 | 9/9 bulundu; ortalama hata `map` **0.40 → 0.08 m**, `odom` 0.95 → 0.44 m |
| D-16 | 10 yeni yerleşim, D-15 sürüşüyle | Mac, Gazebo | 2026-12-13 | **30/30 bulundu**, ortalama hata `map` 0.09 m, en büyük 0.30 m; bir turda robot dönerken uç duvara değdi |
| D-17 | Robot yolunu kendisi buluyor (`move_base`), filtreli ve filtresiz | Mac, Gazebo | 2026-12-14 | 6 turun 4'ü tamamlandı. **2. yerleşimde iki halde de kaldı:** birinde LiDAR'ın görmediği bacaklara çıktı. Filtrenin yararı görülmedi |

## Ortak ayarlar

Aksi yazılmadıkça bütün deneylerde aynıdır.

| Parametre | Değer | Dosya |
|---|---|---|
| Kamera | 640×480, 60° yatay görüş, 10 FPS istenir, 0.15 rad aşağı eğik, yerden 0.58 m | `me48b_bringup/urdf/me48b_extras.urdf.xacro` |
| Işık (D-04'ten beri) | Öne bakan spot, kameranın 7 cm üstünde; açı 0.9 / 1.4 rad, menzil 20 m, zayıflama 0.3 / 0.1 / 0.01, gölgesiz | aynı dosya |
| Etiket | `tag36h11`, 0.20 m, kutu 0.30 m | `me48b_worlds/scripts/make_victim_box.py` |
| Tanıma | `tag_decimate` 1.0, `tag_refine_edges` 1, `max_hamming_dist` 2 | `me48b_mission/config/apriltag_settings.yaml` |
| Konum | Ağırlık 1/mesafe⁴, kapı 1.0 m, en az 5 ölçüm, z ≤ 0 atılır | `me48b_mission/scripts/victim_tracker.py` |
| Karanlık tünel | Güneş yok, ortam ışığı 0.02, gölge yok | `me48b_worlds/worlds/test_tunnel_dark.world` |

**Ölçülenler:** okunan kare sayısı (her konumda 20 karede), kutu merkezinin konum hatası (Gazebo'daki gerçek konuma göre),
atılan ölçüm sayısı, kazazede sayısı, kamera hızı (Hz) ve simülasyon hızı (RTF: 1.0 = gerçek zamanlı).

## D-01: Hesaplanan görüntülerde etiket okuma

- **Soru:** Etiketler doğru basılmış mı, 20 cm 5 m'ye yeter mi, `apriltag_tags.yaml` doğru konum veriyor mu?
- **Beklenti:** Önceden yazılmadı.
- **Yöntem:** Kutu modeli bizim kameranın ölçüleriyle çizildi (aydınlık, gürültü 0.007), AprilTag kütüphanesi ve
  `apriltag_ros`'un konum hesabıyla okundu. Script'ler: `check.py`, `check2.py`, `check3.py`.
- **Sonuç:** 2-10 m'de her karede okundu. Ortalama hata: 2-3 m'de 1 cm'den az, 5 m'de 2-5 cm, 8 m'de 9-16 cm, 10 m'de 12-25 cm.
  Daha ayrıntılı taramada 1920 ölçümün 32'si 12-16 m saptı (6 m/45°, 7 m/40°, 8 m/50°); hepsinde kutu kameranın arkasındaydı.
- **Karar:** z ≤ 0 olan ölçüm atılır (K-021).

## D-02: Aydınlık tünelde etiket okuma

- **Soru:** Launch dosyaları Gazebo'da çalışıyor mu, etiket kaç metreden okunuyor?
- **Beklenti:** Önceden yazılmadı; D-01'e bakarak 5 m'nin tutacağı düşünülüyordu.
- **Yöntem:** `victim_test.launch` + `measure_tag_range`, `test_tunnel.world` (güneşli), kutu yerde, robot ışığı yok. Commit `1082cd9`.
- **Sonuç** (`range_lit.csv`): 2-3 m'de bütün açılarda 20/20; 4 m'de sadece 0°; 5 m ve ötesinde 0/20. **5 m tutmadı.**
- **Neden:** Güneş arkadan geldiği için robota bakan yüz gölgede (`crops.png`). Görüntüler (`yalin_imgs.npz`) 4 kat
  parlatılınca 5 ve 7 m'de okundu, 3 kat yetmedi (`parlaklik_denemesi.py`).
- **Notlar:** Aynı anda Kayra'nın simülasyonu da çalışıyordu. `crops.png`'de ilk kare (3 m, 0°) kutu yerine gelmeden çekildiği
  için boş. Bu ölçüm asıl koşulu (karanlık) göstermez.

## D-03: Tanıma ve konum programı, sahte kamerayla

- **Soru:** Gerçek `apriltag_ros` ile `victim_localizer` birlikte, kamera hareket ederken doğru konum veriyor mu? `place_victims`
  ROS servisleriyle çalışıyor mu?
- **Beklenti:** Önceden yazılmadı.
- **Yöntem:** `fake_camera.py` hareket eden bir kameranın görüntülerini yayınladı (aydınlık, robot konumu kusursuz);
  `fake_gazebo.py` Gazebo servislerinin yerine geçti.
- **Sonuç:** 90 ölçüm, gerçek (7.000, −1.200), bulunan (6.998, −1.200): hata 2 mm. Aynı tohum aynı yeri verdi.
- **Notlar:** Koşul ideal. İlk denemeler Mac'teki ROS paketlerinin eksik kütüphane bağlantısı yüzünden açılmadı; bizim kodla
  ilgisi yoktu.

## D-04: Karanlık tünelde etiket okuma

- **Soru:** Sadece robotun ışığıyla 5 m'den okunuyor mu (K-020)?
- **Beklenti:** Işık etikete önden vuracağı için 5 m'nin tutması (deneyden önce tahmin olarak yazıldı).
- **Yöntem:** `victim_test.launch` + `measure_tag_range`, `test_tunnel_dark.world`, kutu 0.8 m yükseklikte.
- **Sonuç** (`range.csv`): 2-7 m'de bütün açılarda 20/20, **5 m tuttu** (hata 1-7 cm). 8 ve 10 m'de 45° dışında 20/20.
- **Notlar:** 8 ve 10 m'de 45°'de 40 ölçümün 39'u kameranın arkasında çıktı ve atıldı. 2 m'deki hata (4-5 cm) 3 m'dekinden büyük;
  sebep fazla parlama olabilir (tahmin).

## D-05: Sürüş sırasında kazazede konumu

- **Soru:** Robot karanlıkta sürülürken, gerçek EKF odometrisiyle kazazede doğru yerde ve bir kez bulunuyor mu?
- **Beklenti:** Önceden yazılmadı.
- **Yöntem:** Tohum 4 (tek kazazede), ~3 m ileri, bir tam dönüş, 1.5 m daha (`drive.py`). Hedef frame `odom`.
- **Sonuç** (`drive.txt`): 153 ölçüm, yatay hata yolda 4-9 cm, sonda 6 cm; bir kez sayıldı.
- **Notlar:** Script "LiDAR kazazedede 0 nokta" yazdı; bu script'in hatası (LiDAR modelde ters takılı, y işareti ters). Ayrı bir taramada
  sandık ve insanın göründüğü kontrol edildi. Yükseklikteki 13 cm fark `odom` sıfırının yerden 0.13 m yukarıda olmasından.

## D-06: Deney script'inin ilk denemesi (Mac)

- **Soru:** `run_victim_experiment` baştan sona çalışıyor ve bütün kayıtları yazıyor mu?
- **Beklenti:** D-04 ve D-05'e yakın sonuçlar; klasörde `info.txt`, `range.csv` ve her tohum için `drive.csv`, `camera.png`,
  `victims_truth.csv`, `victims_found.csv`.
- **Yöntem:** `run_victim_experiment <klasör> 4`
- **Sonuç** (`D-06_script_denemesi_mac/`): Beklenti tuttu. 5 m'de bütün açılarda 20/20 (hata 1-7 cm); kazazede bir kez sayıldı,
  yatay hata 6 cm; kamera 8.3 Hz, RTF 1.00. Dosyaların hepsi yazıldı (`top.txt` Mac'te boş kalıyor, komut Linux için).

## D-07: Sanal makinede karanlık deney

- **Soru:** Mac'teki sonuçlar takımın ortak ortamında (Ubuntu, GPU yok) da geçerli mi? Işık simülasyonu yavaşlatıyor mu?
- **Yöntem:** `run_victim_experiment <klasör> 4 24 6`, makinede başka simülasyon yokken.
- **Beklenti (2026-12-13, deneyden önce):**
  1. Kamera hızı en az 6 Hz (ışıksız ve aydınlık tünelde 7-8 Hz ölçülmüştü), RTF en az 0.9.
  2. 5 m'de bütün açılarda 20/20, ortalama hata 10 cm'den az.
  3. Tohum 4 ve 24 (kazazede birinci kolda): tek kazazede, yatay hata 15 cm'den az.
  4. Tohum 6 (kazazede ikinci kolda, duvarın arkasında): robot onu göremez, **hiç kazazede raporlanmamalı** (yanlış alarm testi).
- **Sonuç** (`D-07_sanal_makine/`, commit `c3d9b54`, 16:50-16:58):

  | # | Beklenti | Ölçülen | Tuttu mu? |
  |---|---|---|---|
  | 1 | Kamera en az 6 Hz, RTF en az 0.9 | Gerçek zamanda 4.1-4.3 Hz, RTF 0.55-0.56 (simülasyon zamanında 7.4-7.7 Hz) | **Hayır** |
  | 2 | 5 m'de bütün açılarda 20/20, ortalama hata 10 cm'den az | 20/20; hata 7.3 / 2.0 / 1.3 cm (0° / 20° / 45°) | Evet |
  | 3 | Tohum 4 ve 24: tek kazazede, yatay hata 15 cm'den az | Birer kazazede; sonda 5.8 cm ve 3.4 cm (en fazla 12.9 cm, ilk ölçümlerde) | Evet |
  | 4 | Tohum 6: kazazede raporlanmaz | Raporlanmadı | Evet |

- **Hız neden düştü?** Kesin bilinmiyor. Deney boyunca makine doluydu (4 çekirdekte yük 11-16, `D-07_load.txt`): Yusuf'un uzak
  masaüstü tek başına 0.9-1.4 çekirdek kullandı ve ekran koruyucusu (`binaryring`) çalışıyordu; Kayra'nın uzak masaüstü
  ~0.4 çekirdek. Işığın payı bu deneyden ayrılamaz. **Hız ölçümü makine boşken, ışıklı ve ışıksız tekrarlanmalı (D-08).**
- **Notlar:** 8 ve 10 m'de 45°'de 34 ölçüm kameranın arkasında çıktı ve atıldı. 5 m'nin üstündeki sonuçlar Mac'tekiyle aynı
  düzeyde. `kim-var` "simülasyon yok" dese de makine boş olmayabilir; deneyden önce işlemci kullanımına da bakılmalı.

## D-08: Robot ışığı simülasyonu yavaşlatıyor mu?

- **Soru:** D-07'de RTF 0.55'e düştü. Sebep ışık mı, makinedeki diğer işler mi?
- **Yöntem:** Aynı karanlık tünel, ışık kapalı ve açık, sırayla 3'er kez (`run_light_speed_experiment <klasör> 3`). Robot
  duruyor, etiket tanıma kapalı, kamera okunuyor. Her ölçüm 30 s; diğer kullanıcıların işlemci kullanımı da yazılıyor.
- **Karşılaştırma:** K-023 ölçümü (aydınlık test tüneli, ışık yok, tek simülasyon): RTF 0.99, kamera 8.1 Hz.
- **Beklenti (2026-12-13, deneyden önce):**
  1. Işık kapalıyken RTF en az 0.95, kamera en az 7 Hz (K-023 ile aynı düzey).
  2. Işık açıkken RTF farkı 0.05'ten, kamera farkı 1 Hz'den az; yani D-07'deki yavaşlığın sebebi ışık değil.
- **Sonuç** (`D-08_isik_hizi/speed.csv`, commit `5a098a7`, 17:19'da başladı):

  | Tur | RTF kapalı / açık | Kamera (gerçek Hz) kapalı / açık | Diğer kullanıcılar (çekirdek) kapalı / açık |
  |---|---|---|---|
  | 1 | 0.94 / 0.94 | 7.0 / 7.1 | 0.42 / 0.24 |
  | 2 | 0.95 / 0.94 | 7.1 / 7.0 | 0.30 / 0.27 |
  | 3 | 0.93 / 0.86 | 7.2 / 6.4 | 0.40 / 0.95 |
  | Ortalama | 0.94 / 0.91 | 7.1 / 6.8 | 0.37 / 0.49 |

  1. Işık kapalı: kamera tuttu; RTF ortalaması 0.94, 0.95 sınırının **az altında**.
  2. Ortalama fark 0.03 RTF ve 0.3 Hz: **tuttu**. Üçüncü turda tek başına fark 0.07 RTF; o ölçümde diğer kullanıcılar
     0.95 çekirdek kullanıyordu, sebebi bu olabilir ama ayrıca sınanmadı.
- **Karar:** Işık kalır (K-026). D-07'deki 0.55 ışıktan gelmiyor; makinenin doluluğu en olası sebep.

## D-09: Üç kazazede, bütün tünel boyunca tur

- **Soru:** Robot üç kazazedenin hepsini bulup her birini bir kez sayıyor mu? Uzun yolda konum hatası ne kadar büyüyor?
- **Yöntem:** Karanlık tünel, 3 kazazede, tohum 1, 2, 3 (`run_victim_experiment --tour <klasör> 1 2 3`). Robot iki kolu da
  geçip tünelin sonuna gider. Navigasyon henüz yok: yol, gerçek konumlar bilinerek planlanır (`tour_route.py`). Konumlar
  `odom`'a göre, yani harita düzeltmesi (SLAM) olmadan ölçülür. Bu deney keşfi ve navigasyonu sınamaz.
- **Beklenti (2026-12-13, deneyden önce):**
  1. Her turda üç kazazede de bulunur, her biri bir kez sayılır (toplam 9/9).
  2. Birinci koldaki kazazedelerin konum hatası 0.3 m'den az.
  3. İkinci koldakilerin hatası daha büyük ama 0.6 m'den az: robot ilerledikçe ve dönünce odometri kayar.
  4. Robot hiçbir şeye çarpmadan turu bitirir.
- **RViz:** İşaretler tur sırasında RViz'de gözle de kontrol edilir (`TODO.md`, RViz satırı).
- **Sonuç** (`D-09_uc_kazazede_tur/`, commit `5e5fa11`, 17:23'te başladı; RTF 0.97-1.00, kamera 8.0-8.7 Hz):

  | Tohum | Birinci kol | İkinci kol | Bulunmayan |
  |---|---|---|---|
  | 1 | 2: 0.14 m | 1: 0.83 m | 0 (9.43, 2.95) |
  | 2 | 2: 0.22 m | 1: 0.62 m | 0 (2.33, -1.08) |
  | 3 | 2: 0.09 m | 0: 0.99 m | 1 (9.32, 3.24) |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | 9/9 bulunur, her biri bir kez | **Hayır:** 6/9 bulundu. Bulunanların hepsi bir kez sayıldı, yanlış kazazede yok |
  | 2 | Birinci kolda hata 0.3 m'den az | Evet (0.09-0.22 m) |
  | 3 | İkinci kolda hata 0.6 m'den az | **Hayır** (0.62-0.99 m) |
  | 4 | Çarpmadan bitirir | Üç turu da bitirdi; çarpma ayrıca ölçülmedi |

- **Neden 3 kazazede bulunmadı?** Kamera sadece öne, 60° bakıyor. Planlanan yol üzerinde geometri hesabı yapıldı (±27°,
  duvar arkası sayılmadı): bu üç kazazede yol boyunca hiç görüş alanına girmiyor, bulunan altısı giriyor. İkisi köşeyi
  dönünce hemen yanda, biri başlangıcın yanında kalıyor. Robotun arada durup çevresine bakması ya da kameranın daha
  geniş olması gerekir; hangisi olacağına karar verilmedi.
- **Hata neden büyük?** Kazazedelerin hatası, görüldükleri andaki odometri kaymasıyla neredeyse aynı (fark en çok ~5 cm). Yani
  tanıma doğru, robotun kendi konumu yanlış: odometri 12-15 m'de 0.4-0.9 m kayıyor, yön hatası 1°'den az. Kaymanın ilk
  0.3-0.4 m'si üç turda da 3. ve 6. metreler arasında (kaya yığınının yanında) oluşuyor; sebebi bilinmiyor.
- **Dikkat:** Hata 1.0 m'lik kapıya yaklaştı. Robot aynı kazazedeyi daha çok kaydıktan sonra yeniden görürse ölçüm
  reddedilir. SLAM gelince `target_frame:=map` ile tekrarlanmalı.
- **Tekrar, RViz açıkken** (`rviz_seed_1/`, tohum 1; asıl üç turun parçası değil): yine aynı iki kazazede bulundu, ama ikinci
  koldakinin hatası 0.83 yerine **1.4 m** oldu. Kayma turdan tura değişiyor, yani yukarıdaki 0.99 m üst sınır değil.
  RViz görüntüsüne bakıldı (`rviz_ustten.png`, `rviz_yakin.png`; `rviz_shot.cpp` ile kaydedildi): iki işaret ve adları
  görünüyor, Kazazede 1 lazerin gördüğü insan ve sandığın yanında, Kazazede 2 birinci kolda. Bu, işaretlerin doğru
  çizildiğini gösterir; odometri kaymasını göstermez, çünkü robot ve işaret birlikte kayıyor.

## D-10: Üç kazazede, gidiş-dönüş

- **Soru:** D-09'da kaçan üç kazazedeyi robot girişe dönerken bulur mu?
- **Ön hesap** (`D-10_gidis_donus/gorus_hesabi.py`, simülasyon değil): 60 yerleşim, 180 kazazede. Planlanan yolda 5 m içinde ve ±27°'de
  görünmeyen kazazede: sadece giderken 48, gidiş ve dönüşte 0. (Rota D-12'de tünelin ortasına alındı; script artık 49 ve 3 verir.)
- **Yöntem:** D-09 ile aynı tünel ve tohumlar (1, 2, 3); robot tünelin sonunda olduğu yerde döner ve aynı yoldan başlangıca gelir
  (`run_victim_experiment --round-trip <klasör> 1 2 3`). Konumlar yine `odom`'a göre.
- **Beklenti (2026-12-13, deneyden önce):**
  1. 9/9 kazazede bulunur; D-09'da kaçan üçü dönüşte bulunur.
  2. Her kazazede bir kez sayılır, yanlış kazazede yok.
  3. Konum hatası yine odometri kaymasından gelir: dönüşte bulunanlarda 0.5 m'den büyük olabilir (sınır konmadı, ölçülecek).
  4. Robot üç turda da başlangıca döner.
- **Sonuç** (`D-10_gidis_donus/`, commit `18438ca`; RTF 0.99-1.00, kamera 7.8-8.3 Hz). Yatay hata, tur sonunda:

  | Tohum | Kazazede 0 | Kazazede 1 | Kazazede 2 |
  |---|---|---|---|
  | 1 | 0.74 m (dönüşte bulundu) | 0.61 m | **1.10 m** (giderken 0.15 m idi) |
  | 2 | 0.07 m (dönüşte bulundu) | 0.64 m | 0.07 m |
  | 3 | 0.54 m | 0.40 m (dönüşte bulundu) | 0.23 m |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | 9/9 bulunur, kaçan üçü dönüşte bulunur | Evet |
  | 2 | Her biri bir kez, yanlış kazazede yok | Evet |
  | 3 | Hata odometri kaymasından gelir | Kısmen: tohum 1, kazazede 2'de kod iyi konumu bozdu |
  | 4 | Robot başlangıca döner | Evet |

- **Bulunan hata:** Tohum 1'de kazazede 2 giderken iyi ölçülmüştü. Dönüşte odometri 1.5 m kadar kaymıştı; uzaktan gelen 6
  ölçüm kapının dışında ama birbiriyle tutarlıydı ve kod konumu onlardan yeniden başlattı. Artık yeni ölçümlerin toplam
  ağırlığı eskisinden az olmamalı (`victim_tracker.py`; testi eski kodda kalıyor).
- **Odometri:** Yön hatası hep 1°'den az, ama konum 1.6 m'ye kadar kayıyor ve turdan tura değişiyor. Sebebi bilinmiyor.

## D-11: D-10'un düzeltilmiş kodla tekrarı

- **Soru:** Yeni kural iyi bir konumu dönüşte koruyor mu, bulma oranını bozuyor mu?
- **Yöntem:** D-10 ile aynı, sadece `victim_tracker.py` değişti.
- **Beklenti (2026-12-13, deneyden önce):**
  1. 9/9 bulunur, her biri bir kez.
  2. Giderken bulunan hiçbir kazazedenin hatası dönüşte 0.3 m'den fazla artmaz.
- **Dikkat:** Kayma her turda farklı olduğu için hatayı doğuran durum bu turlarda hiç oluşmayabilir; onu birim testi sınıyor.
- **Sonuç** (`D-11_gidis_donus_duzeltme/`, commit `28a2b5d`). Yatay hata:

  | Tohum | Kazazede 0 | Kazazede 1 | Kazazede 2 | Robot döndü mü? |
  |---|---|---|---|---|
  | 1 | 1.02 m (dönüşte) | 0.77 m | 0.18 m | Evet |
  | 2 | 1.19 m (dönüşte) | 0.68 m | 0.22 m | Evet |
  | 3 | 0.90 m | 0.57 m (dönüşte, 5 ölçüm) | 0.15 m | **Hayır**, köşede takıldı |

  1. 9/9 bulundu, her biri bir kez: **tuttu**. 3. turda sayı, robot takılana kadar olandır.
  2. Giderken bulunanların hatası dönüşte en çok 0.04 m arttı: **tuttu** (3. tur yarım).
- **Takılma:** Robot iç köşede, (9.3, 1.3)'te yaklaşık 45° yan yatmış bulundu (Gazebo'daki gerçek konumdan); 240 s dolunca deney bıraktı,
  bu yüzden `seed_3/drive.csv` yok (çıktı `drive.txt`'te).
- **Sebep (test rotası):** `tour_route.py` en kısa yolu 0.5 m payla seçiyordu; yolun yaklaşık yarısı engellere 0.6 m'den yakındı.
  Husky'nin köşegeninin yarısı da ~0.6 m. Rota artık tünelin ortasını tercih ediyor. D-09 ve D-10'da da sürtünme olmuş
  olabilir; o deneylerde eğim ve sürekli konum kaydedilmedi, bu yüzden oralardaki kayma değerlerine **güvenilmemeli**.

## D-12: D-11, rota tünelin ortasından

- **Soru:** Robot bir yere değmeden sürülünce odometri ne kadar kayıyor, kazazedelerin konum hatası ne oluyor?
- **Yöntem:** D-11 ile aynı; rota değişti, gerçek konum, odometri ve eğim 10 Hz'de `track.csv`'ye yazılıyor. Robot 25°'den çok
  yatarsa tur durur.
- **Beklenti (2026-12-13, deneyden önce):**
  1. Robot üç turda da başlangıca döner; en büyük eğim 5°'den az.
  2. 9/9 kazazede bulunur, her biri bir kez.
  3. Kaymanın çoğu sürtünmeden geliyorsa kazazede hatalarının hepsi 0.5 m'nin altına iner. İnmezse sebep başka
     (ör. Husky'nin hazır EKF ayarı) ve Yalın bakar.
- **Sonuç** (`D-12_orta_rota/`, commit `a1fa18a`). Yatay hata, tur sonunda:

  | Tohum | Kazazede 0 | Kazazede 1 | Kazazede 2 | En büyük eğim |
  |---|---|---|---|---|
  | 1 | 0.99 m (dönüşte) | 0.77 m | 0.24 m | 1.5° |
  | 2 | 0.80 m (dönüşte) | 1.18 m | 0.23 m | 1.8° |
  | 3 | 0.69 m | 0.67 m (dönüşte) | 0.17 m | 2.3° |

  1. Üç turda da döndü, eğim 5°'den az: **tuttu**.
  2. 9/9, her biri bir kez: **tuttu**.
  3. Hatalar 0.5 m'nin altına inmedi: **tutmadı**. Kaymanın ana sebebi sürtünme değil (D-11'deki varsayım yanlıştı).
- **Kayma nerede oluşuyor?** (`kayma_analizi.py`, 1 s'lik parçalar) Yön hatası en çok 1.9°. Odometri (`/odometry/filtered`) ileri yolu
  kısa ölçüyor: gerçek 43.6 / 44.1 / 43.6 m, odometri 40.3 / 40.3 / 40.9 m. Eksiğin 1.8-1.9 m'si her turda düz giderken birikiyor.
  Neden kısa ölçtüğü araştırılmadı (tekerlek ölçüsü, patinaj ya da hazır EKF ayarı olabilir; tahmin). EKF işi Yalın'da.
  **Karşılaştırma:** Sanal makinedeki ölçümde (K-027; 41.6 m, aynı tünel, engelsiz sürüş) EKF'in son hatası 0.30 m, en
  büyüğü 0.42 m. Yani bu kayma genel olmayabilir; fark Mac'teki kurulumdan ya da bizim sürüşten gelebilir (tahmin).
- **Rotaya bağlılık:** Yeni rotada hesapla 180 kazazedenin 3'ü iki yönde de görünmüyor (eski rotada 0). Dönüşte bakmak tek başına
  garanti değil; her 4 m'de bir tur dönmek hesapta hepsini görüyor.

## D-13: Kazazede konumları SLAM haritasında

- **Soru:** Konumları `odom` yerine gmapping'in verdiği `map`'e göre hesaplamak, D-12'deki 1 m'lik hatayı düşürüyor mu?
- **Yöntem:** D-12 ile aynı üç yerleşim ve rota, ek olarak `slam.launch` (K-027 ayarları, değiştirilmedi). Aynı sürüşte iki
  `victim_localizer` çalışır: biri `map`'e, biri `odom`'a göre (`run_victim_experiment --slam --round-trip <klasör> 1 2 3`).
  Robotun SLAM'e göre konumu `track.csv`'ye, harita `map.pgm`'ye yazılır.
- **Beklenti (2026-12-13, deneyden önce):**
  1. `map`'e göre 9/9 kazazede bulunur, her biri bir kez.
  2. `map`'e göre bütün hatalar 0.4 m'den az (K-027'de SLAM'in en büyük hatası 0.32 m + tanıma hatası birkaç cm).
  3. Aynı sürüşte `odom`'a göre hatalar daha büyük.
  4. Robot üç turda da başlangıca döner.
- **Sonuç** (`D-13_slam_haritasi/`, `slam_karsilastirma.py`). Aynı sürüşte yatay hata, `map` / `odom`:

  | Tohum | Kazazede 0 | Kazazede 1 | Kazazede 2 |
  |---|---|---|---|
  | 1 | 0.38 / 0.85 m | 0.39 / 1.15 m | 0.25 / 0.12 m |
  | 2 | 0.57 / 0.74 m | 0.61 / 1.21 m | 0.31 / 0.42 m |
  | 3 | 0.40 / 1.46 m | 0.44 / 1.32 m | 0.24 / 1.26 m |
  | **Ortalama / en büyük** | | | **`map` 0.40 / 0.61 m, `odom` 0.95 / 1.46 m** |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | `map`'e göre 9/9, her biri bir kez | Evet |
  | 2 | `map`'e göre bütün hatalar 0.4 m'den az | **Hayır:** 9'un 4'ü 0.40-0.61 m |
  | 3 | `odom`'a göre hatalar daha büyük | 9'un 8'inde evet |
  | 4 | Robot başlangıca döner | Evet (eğim en çok 1.9°) |

- **Kalan hata nereden?** SLAM'in robot konumundan: RMS 0.38 / 0.53 / 0.43 m, en büyük 0.96 m. Hata neredeyse hep birinci kolun
  boyunca (x): SLAM ilk kolu ~0.4 m kısa tutuyor, haritada iki uçtaki duvar çift çiziliyor (`haritalar.png`).
- **K-027'deki ölçümle fark:** Aynı gmapping ayarıyla sanal makinede SLAM RMS 0.12 m, EKF RMS 0.19 m idi (K-027). Bizde EKF RMS
  0.87-1.07 m. Fark Mac'teki kurulumdan, kazazedelerin arasından kıvrılarak sürüşten ya da başka bir şeyden gelebilir
  (tahmin). Ayırmak için bu deneyin aynısı sanal makinede çalıştırılmalı.
- **Not:** Mac'te `map_server` yok; haritalar `harita_kaydet.py` ile, sürüş sırasında aralıklı kaydedildi.

## D-14: D-13'ün sanal makinede tekrarı

- **Soru:** D-13'te kalan 0.4 m'lik hata Mac'teki kurulumdan mı, yoksa sürüşten ya da SLAM ayarından mı geliyor?
- **Yöntem:** D-13 ile aynı komut, kod, yerleşim ve rota; sadece makine farklı. Makinede başka simülasyon yokken çalıştırılır.
- **Beklenti (2026-12-13, deneyden önce):**
  1. `map`'e göre 9/9 kazazede bulunur, her biri bir kez; robot üç turda da döner.
  2. Sebep Mac ise EKF ve SLAM hatası K-027 düzeyine iner (RMS: EKF ~0.2 m, SLAM ~0.1 m) ve `map`'e göre kazazede hataları
     0.4 m'nin altında kalır. İnmezse sebep sürüş ya da ayardır.
  3. RTF en az 0.9 (D-08'de 0.91-0.94; burada ek olarak tanıma ve SLAM çalışıyor, tutmayabilir).
- **Sonuç** (`D-14_slam_sanal_makine/`, commit `b6d66bd`; D-13'teki script ile hesaplandı). Yatay hata, `map` / `odom`:

  | Tohum | Kazazede 0 | Kazazede 1 | Kazazede 2 |
  |---|---|---|---|
  | 1 | 0.41 / 1.22 m | 0.81 / 1.39 m | 0.24 / 0.11 m |
  | 2 | 0.17 / 1.06 m | 0.69 / 2.02 m | 0.19 / 0.09 m |
  | 3 | 0.18 / 1.02 m | 0.06 / 1.24 m | 0.07 / 0.32 m |
  | **Ortalama / en büyük** | | | **`map` 0.31 / 0.81 m, `odom` 0.94 / 2.02 m** |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | 9/9, her biri bir kez; robot döner | Evet (eğim en çok 2.4°) |
  | 2 | Sebep Mac ise hata K-027 düzeyine iner | **İnmedi:** EKF RMS 0.98-1.49 m, SLAM RMS 0.24-0.64 m. Sebep Mac değil |
  | 3 | RTF en az 0.9 | **Hayır:** 0.87 (kamera gerçek zamanda 6.5-6.6 Hz) |

- **Kayma ne zaman oluşuyor?** (`hiz_karsilastirma.py`, tohum 3, saniye saniye) İlk 6 s düz sürüşte odometri gerçekle aynı. Sonra bazı
  anlarda robot düz ve hızlı giderken tekerlek odometrisi yavaşladığını söylüyor (ör. 12. s: gerçek 0.45, odometri 0.19 m/s);
  hemen ardından robot hızla dönüyor. **Yorum (tahmin, komutlar kaydedilmediği için kanıtlanmadı):** test sürüşü aynı anda hem
  ilerle hem dön komutu veriyor; Husky yan kayarak döndüğü için dönüş komutuna hemen uymuyor, tekerlekler zeminde kayıyor ve
  yol kısa ölçülüyor. Sınamak için: önce yerinde dönüp sonra düz giden sürüşle aynı deney.
- **Sonuçları:** Bu, D-12 ve D-13'teki "Mac'ten olabilir" ihtimalini eler. Yorum doğruysa navigasyon ayarlarında (DWA) ilerlerken
  dönüş hızının sınırlanması gerekir.

## D-15: Önce yerinde dön, sonra düz git

- **Soru:** Kayma, ilerlerken aynı anda dönmekten mi geliyor (D-14'teki tahmin)?
- **Yöntem:** D-13 ile aynı (Mac, tohum 1, 2, 3, gidiş-dönüş, SLAM), sadece sürüş farklı: yol düz parçalara bölünür, robot köşede
  durup döner, sonra düz gider; düz giderken düzeltme en çok 0.1 rad/s (`run_victim_experiment --stop-turn --slam --round-trip`).
  Gönderilen hız komutları da artık `track.csv`'de. Karşılaştırma: D-13 (aynı makine, kıvrılarak sürüş).
- **Beklenti (2026-12-13, deneyden önce):**
  1. Tahmin doğruysa EKF'in RMS hatası D-13'teki 0.87-1.07 m'den en az yarıya iner. İnmezse tahmin yanlıştır.
  2. `map`'e göre bütün kazazede hataları 0.4 m'den az.
  3. 9/9 bulunur, her biri bir kez; robot üç turda da döner.
- **Sonuç** (`D-15_don_sonra_git/`). Yatay hata, `map` / `odom`:

  | Tohum | Kazazede 0 | Kazazede 1 | Kazazede 2 | EKF RMS (D-13 → D-15) | SLAM RMS (D-13 → D-15) | Süre (D-13 → D-15) |
  |---|---|---|---|---|---|---|
  | 1 | 0.31 / 1.06 m | 0.13 / 0.51 m | 0.05 / 0.46 m | 0.87 → 0.69 m | 0.38 → 0.16 m | 137 → 203 s |
  | 2 | 0.02 / 0.50 m | 0.03 / 0.11 m | 0.01 / 0.13 m | 0.93 → 0.39 m | 0.53 → 0.09 m | 144 → 249 s |
  | 3 | 0.08 / 0.50 m | 0.05 / 0.50 m | 0.07 / 0.14 m | 1.07 → 0.58 m | 0.43 → 0.10 m | 134 → 196 s |

  1. EKF hatası en az yarıya iner: **kısmen.** Ortalama 0.96 → 0.55 m (%42 azaldı); sadece 2. tohumda yarıdan fazla azaldı.
     Kıvrılarak sürüş kaymanın büyük bir sebebi, ama tek sebebi değil.
  2. `map`'e göre bütün kazazede hataları 0.4 m'den az: **tuttu** (ortalama 0.08, en büyük 0.31 m).
  3. 9/9, her biri bir kez; robot döndü: **tuttu** (eğim en çok 1.9°).
- **Sonuçları:** Aynı tespit koduyla hata beşte bire indi, yani konum hatası sürüş biçimine bağlı. Bedeli: tur %40-75 uzun sürüyor.
  Navigasyon ayarlanırken (DWA) ilerlerken dönüş hızının sınırlanması denenmeli. Sürüş başına sadece 3 tur var.

## D-16: 10 yeni yerleşim

- **Soru:** D-15'teki sonuç başka kazazede yerleşimlerinde de tutuyor mu? Robot hangi kazazedeleri kaçırıyor?
- **Yöntem:** D-15 ile aynı komut, tohum 4-13 (daha önce üç kazazedeyle hiç denenmedi), 30 kazazede.
- **Ön hesap** (`gorus_hesabi.py`, deney klasöründe): 30 kazazedenin hepsi gidişte ya da dönüşte en az 0.7 m boyunca görüş alanında.
- **Beklenti (2026-12-13, deneyden önce):**
  1. 30 kazazedenin en az 29'u bulunur, hiçbiri iki kez sayılmaz, yanlış kazazede yok.
  2. `map`'e göre ortalama hata 0.2 m'den az, en büyük 0.5 m'den az.
  3. Robot en az 9 turda başlangıca döner.
- **Sonuç** (`D-16_on_yerlesim/`, commit `adb9ba1`; D-13'teki script ile hesaplandı; RTF 0.99-1.00, tur 191-273 s). Yatay hata, `map` / `odom`:

  | Tohum | Kazazede 0 | Kazazede 1 | Kazazede 2 | En büyük eğim |
  |---|---|---|---|---|
  | 4 | 0.04 / 0.09 m | 0.12 / 0.31 m | 0.08 / 0.26 m | 1.7° |
  | 5 | 0.30 / 0.13 m | 0.13 / 0.12 m | 0.10 / 0.04 m | 1.4° |
  | 6 | 0.09 / 0.07 m | 0.16 / 0.33 m | 0.01 / 0.11 m | **19.4°** |
  | 7 | 0.23 / 0.42 m | 0.17 / 0.69 m | 0.07 / 0.21 m | 1.4° |
  | 8 | 0.06 / 0.15 m | 0.06 / 0.45 m | 0.06 / 0.38 m | 1.6° |
  | 9 | 0.13 / 0.21 m | 0.10 / 0.16 m | 0.08 / 0.11 m | 1.2° |
  | 10 | 0.07 / 0.35 m | 0.15 / 0.80 m | 0.01 / 0.09 m | 2.0° |
  | 11 | 0.03 / 0.75 m | 0.05 / 0.37 m | 0.02 / 0.98 m | 1.7° |
  | 12 | 0.07 / 0.52 m | 0.05 / 0.43 m | 0.08 / 0.35 m | 1.9° |
  | 13 | 0.14 / 0.42 m | 0.12 / 0.24 m | 0.07 / 0.86 m | 1.4° |
  | **Ortalama / en büyük** | | | **`map` 0.09 / 0.30 m, `odom` 0.35 / 0.98 m** | |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | En az 29/30, iki kez sayılan ya da yanlış kazazede yok | Evet: 30/30, fazladan yok |
  | 2 | `map` ortalama 0.2 m'den, en büyük 0.5 m'den az | Evet: 0.09 ve 0.30 m |
  | 3 | Robot en az 9 turda döner | Evet: 10/10 |

- **Temas:** Tohum 6'da robot tünelin sonunda geri dönmek için yerinde dönerken (10.4, 11.5)'te 0.2-0.5 m kayıp büyük olasılıkla uç duvara (y = 12)
  değdi, 19° eğildi ve kendiliğinden kurtuldu. Dar yerde yerinde dönmek risksiz değil.
- **Sınırlar:** Rota, kazazedelerin ve engellerin gerçek yeri bilinerek planlandı; navigasyon ve keşif sınanmadı. Dünya küçük ve düz
  duvarlı test tüneli, maden değil. Ölçüm Mac'te; sanal makinede bu sürüşle henüz tekrarlanmadı.
- **Yerleşimler** (`D-16_on_yerlesim/kroki.png`): 12 kazazede birinci, 18'i ikinci kolda. Yerleştirme kuralındaki boşluklar (başlangıç,
  engeller, uçlar) yüzünden hepsi dört dar bölgeye düşüyor: birinci kolda x = 2.3-2.4 ve 6.8-7.5, ikinci kolda y = 2.7-3.5 ve
  9.1-10.7. Yani 30 kazazede 30 farklı durum değil; sonuç bu dört bölge için geçerli.

## D-17: Robot yolunu kendisi buluyor (`move_base`)

- **Soru:** `move_base` robotu haritayı önceden bilmeden tünelin sonuna götürüp geri getiriyor mu? `me48b_turn_filter` (K-030) işe
  yarıyor mu?
- **Yöntem:** Mac, karanlık tünel, tohum 1, 2, 3. Robota sadece iki hedef verilir: tünelin sonunda boş bir nokta ve başlangıç. Yolu,
  çıkardığı haritadan kendisi bulur. Hedef noktanın boş olması gerçek konumlardan seçilir; sürüşte gerçek konum kullanılmaz. Aynı
  üç yerleşim iki kez: filtreli (`--navigate`) ve filtresiz (`--navigate-unfiltered`).
- **Önce yapılan deneme** (`ilk_deneme/`, tohum 1, filtreli, ölçüm değil; beklentiler bu görüldükten sonra yazıldı): hedefe gitti ve
  döndü, 190 s, 3/3 kazazede, hata ortalama 0.09 m, en büyük 0.17 m.
- **Beklenti (2026-12-14, altı turdan önce):**
  1. Filtreli üç turda da iki hedefe varır, eğim 5°'den az.
  2. Filtreli turlarda 9/9 kazazede, `map`'e göre ortalama hata 0.2 m'den az.
  3. Filtresiz turlarda ortalama hata daha büyük, süre daha kısa.
  4. Risk: LiDAR kazazedenin bacaklarını görmediği için robot bacakların üstünden geçebilir (bkz. K-030); gövdeye uzaklık ölçülecek.
- **Sonuç** (`D-17_move_base/`; uzaklıklar `uzaklik.py`, hatalar D-13'teki script ile). Hata `map`'e göre ortalama / en büyük:

  | Tohum | Filtreli | Filtresiz |
  |---|---|---|
  | 1 | Tamam, 216 s, 3/3, 0.17 / 0.30 m, eğim 0.7° | Tamam, 219 s, 3/3, 0.25 / 0.65 m, eğim 5.6° |
  | 2 | **Yarıda kaldı** (ilk hedefe varamadı), 3/3, 0.06 / 0.11 m | **Yarıda kaldı** (yolun başında), 1/3, 3.22 m |
  | 3 | Tamam, 224 s, 3/3, 0.34 / 0.38 m, eğim 3.8° | Tamam, 173 s, 3/3, 0.05 / 0.07 m, eğim 1.1° |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | Filtreli üç turda iki hedefe varır, eğim 5°'den az | **Hayır:** 3 turun 2'si (eğim beklentisi tuttu) |
  | 2 | Filtreli 9/9, ortalama hata 0.2 m'den az | Evet (0.19 m), ama 2. tur yarım |
  | 3 | Filtresiz daha hatalı, daha hızlı | **Görülmedi:** tamamlanan 1. ve 3. tohumlarda ortalama filtreli 0.26 m, filtresiz 0.15 m |
  | 4 | Risk: bacakların üstünden geçme | **Oldu** (filtresiz, tohum 2) |

- **Filtresiz, tohum 2:** Robot (2.3, -0.3)'te kazazede 0'ın bacaklarına çıktı (eğim 11.7°). LiDAR yerden 0.44 m'de olduğu için bacaklar
  haritada ve costmap'te yok. Tekerlekler boşa döndü, odometri 10 m saydı, harita bozuldu.
- **Filtreli, tohum 2:** Bu turda harita ikinci kolda ~0.6 m kısa kaldı. Hedef gerçek koordinatla verildiği için haritadaki uç duvara
  çok yakın düştü; robot duvara 0.05 m kala sıkıştı. Keşifte hedefler haritadan seçileceği için bu kısmen deneyin kurgusundan gelir.
- **Diğer turlarda da pay az:** robotun gövdesi kazazedenin sınır kutusuna 0-13 cm yaklaşıyor, bazen 4-10 cm içine giriyor.
- **Sonuçları:** (1) Alçak engelleri görecek bir sensör gerekli. (2) Filtrenin `move_base` ile yararı kanıtlanmadı, K-030 "Önerildi"
  kalır. (3) Hedef uç duvardan daha uzakta seçilmeli.
- **D-17'den sonraki denemeler** (`sonraki_denemeler/`, ölçüm değil: beklentileri önceden yazılmadı, her ayar tek turla denendi).
  Hepsinde alçak lazer (K-031) açık, yerleşim 2 (deneme 3'te ayrıca yerleşim 3); deneme 2-5 filtreli, 6 filtresiz:

  | Deneme | Sonuç |
  |---|---|
  | 2 | Yarıda kaldı: yol açıkken durdu, plan boş geldi ("empty transformed plan") |
  | 3 | Yerleşim 2 sütunun yanında sıkıştı; yerleşim 3 **tamamlandı** |
  | 4 | Yarıda kaldı: yine boş plan. Costmap'te bacaklar ve önündeki boşluk doğruydu |
  | 5 | İlk hedefe vardı, dönüşte uç duvarda sıkıştı |
  | 6 (filtresiz) | İlk hedefe vardı, dönüşte kazazede 1'in bacaklarına çıktı (eğim 30°) |

  Kayıtlardan (`donus_takibi.py`, 2 s'lik pencereler): yerinde 0.3-0.4 rad/s komutunda robot istenen dönüşün %27'sini (filtreli) ve
  %49'unu (filtresiz) yaptı, 0.5-0.6'da %97 ve %91'ini. Yerinde dönerken saniyede 5-8 cm kaydı, odometri bunu görmedi.
  Deneme 6'da ilk temas gövdenin ön sol köşesinde (`bacak_uzakligi.py`); alçak lazer ±1.5 rad gördüğü için orası kör noktada.

## D-18: Robot yerinde hangi hızda gerçekten dönüyor?

- **Soru:** DWA'nın en düşük dönüş hızı (`min_vel_theta`, şimdi 0.3 rad/s) kaç olmalı? Dönerken fark edilmeyen kayma hıza bağlı mı?
- **Yöntem:** Mac, karanlık tünel, kazazede yok. 0.2'den 1.0 rad/s'e 9 hız, sağa ve sola, 3'er tekrar (54 ölçüm), karışık sırayla.
  Her ölçümden önce robot başlangıca konur, 5 s döner; ilk 1 s (hızlanma) sayılmaz. Gerçek konum Gazebo'dan. Script'ler
  `D-18_donus_hizi/` içinde: `calistir.sh`, `donus_hizi.py`.
- **Beklenti (2026-12-14, deneyden önce; D-17 kayıtlarına bakılarak):**
  1. 0.3 rad/s ve altında robot istenen dönüşün yarısından azını yapar.
  2. 0.6 rad/s ve üstünde en az %90'ını yapar.
  3. Sağa ve sola dönüş arasında belirgin fark yoktur (ortalamalar arası 10 puandan az).
  4. 90° dönüş başına fark edilmeyen kayma, hız arttıkça azalır.
- **Karar kuralı:** `min_vel_theta`, iki yönde de ortalama en az %90'a ulaşan en düşük hız olur.
- **Ek deneyler (2026-12-14, ilk deneyin ilk 8 ölçümü görüldükten sonra yazıldı):** İlk ölçümlerde robot komuttan **hızlı** döndü
  (%130-155), oysa D-15 - D-17 sürüşlerinde yavaş kalmıştı. Fark sürüşten mi geliyor? Robot başlangıca konduktan sonra önce 2 m
  düz gider (0.4 m/s), sonra döner: (a) 2 s bekleyip (`mac_sur_bekle`), (b) beklemeden (`mac_sur`). İkisi aynı anda, ayrı portlarda.
  Beklenti: ikisinde de 0.3 rad/s'deki pay ilk deneydekinden düşük olur; olmazsa sebep düz sürüş değildir.
- **Tekerlek sürtünmesi (2026-12-14, (a) ve (b) sürerken yazıldı; orada pay %12-144 arasında dağılıyordu):** Husky modelinde sürtünme
  yönü (`fdir1 = 1 0 0`) tekerleğe bağlı, yani tekerlekle birlikte dönüyor olabilir; o zaman tutuş tekerleğin o anki açısına
  bağlı olur (tahmin). (b) ile aynı deney, modelde tek değişiklikle, üçü aynı anda: `dingil` (`fdir1 = 0 0 1`, çarpışma silindirinin ekseni, yani dingil boyunca:
  tekerlek dönse de değişmez), `yonsuz` (`fdir1` yok), `yumusak` (temas sertliği `kp` 1e7 yerine 1e5).
  Beklenti: tahmin doğruysa `dingil`de pay hep birbirine yakın çıkar (aynı hızda en küçük ile en büyük arası 20 puandan az);
  `yumusak` tek başına düzeltmez.

  Gazebo'nun kaynak kodu tahminin ilk yarısını doğruluyor: `fdir1` çarpışma şekliyle birlikte döner (gazebo-classic, `gazebo11`,
  `physics/ode/ODEPhysics.cc`, satır 1128-1132). Ama `dingil`in ilk 4 ölçümünde pay yine %25-119 dağıldı, yani tek sebep bu değil.
  Bunu görünce iki değişiklik daha eklendi: `yanakaygan` (`dingil` + yana doğru sürtünme 0.3, ileri 1.0; robot dönerken
  tekerlekler yana kaymak zorunda) ve `sonumlu` (`kp` 1e5, `kd` 1000). Beklenti: en düzenli dönüş `yanakaygan`da olur.

- **Sonuç** (her satır 54 ölçüm; `ozet.py`). Pay: gerçek dönüş hızı / komut. Görünmeyen kayma: gerçek konumun, odometrinin
  söylemediği değişimi, 90° dönüş başına ortanca:

  | Deney | Model | Pay ort. | Pay std. sapma | Kayma / 90° |
  |---|---|---|---|---|
  | `mac` | Husky, hiç sürmeden | 1.27 | 0.16 | 0.15 m |
  | `mac_sur_bekle` | Husky, 2 m sonra, beklemeli | 0.93 | 0.33 | 0.21 m |
  | `mac_sur` | Husky, 2 m sonra | 0.89 | 0.38 | 0.17 m |
  | `mac_sur_dingil` | `fdir1` dingil boyunca | 0.77 | 0.54 | 0.78 m |
  | `mac_sur_yonsuz` | `fdir1` yok | 0.79 | 0.30 | 0.22 m |
  | `mac_sur_yumusak` | `kp` 1e5 | 0.55 | 0.17 | 0.36 m |
  | `mac_sur_sonumlu` | `kp` 1e5, `kd` 1000 | 0.73 | 0.30 | 0.30 m |
  | **`mac_sur_yanakaygan`** | **`fdir1` dingil boyunca, yana sürtünme 0.3** | **1.56** | **0.00** | **0.08 m** |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | 0.3 ve altında payın yarısından az | **Hayır** (hiç sürmeden %95-156); 2 m sürünce 0.2'de evet (%35), 0.3'te hayır (%56) |
  | 2 | 0.6 ve üstünde en az %90 | Ortalama evet, ama 0.6'da tek tek ölçümler %57'ye iniyor |
  | 3 | Sağ ve sol farkı 10 puandan az | Hiç sürmeden evet; 2 m sonra **hayır** (14 puan) |
  | 4 | Hız arttıkça 90° başına kayma azalır | Net değil |
  | Ek | Düz sürüş payı düşürür | Evet (0.3 rad/s: %117'den %56-82'ye) |
  | Sürtünme | `dingil` düzeltir | **Hayır**, kaymayı artırdı |
  | Sürtünme | En düzenlisi `yanakaygan` | Evet |

- **Yorum:** Düzensizliğin kaynağı simülasyondaki tekerlek sürtünmesi. Dönerken tekerlekler yana kaymak zorunda; yana ve ileri
  sürtünme eşitken robot bazen tutunup kalıyor. Yana sürtünme düşünce tutarlı dönüyor. Payın 1.00 yerine 1.56 olması kontrolcünün
  `wheel_separation_multiplier: 1.875` ayarından (Husky'nin dönememesini telafi ediyor); 1.875 / 1.56 = 1.20 ile 54 ölçümün hepsi %100-108, neredeyse hepsi %100 (`mac_sur_yanakaygan_1.2`).
- **Karar kuralına göre** şimdiki modelde ortalaması iki yönde %90'a ulaşan bir hız seçilebilir (0.8), ama tek tek ölçümler yine
  dağınık. Bu yüzden önce sürtünme modeli düzeltilip yol bulma onunla denenecek (D-20).
- **Sınır:** 0.3 bizim seçtiğimiz bir değer, gerçek Husky'den ölçülmedi. Model değişikliği EKF ve SLAM sonuçlarını da (K-027) etkiler.

## D-19: Mac aynı anda kaç simülasyon kaldırıyor?

- **Soru:** Deneyleri paralel çalıştırırken simülasyon ve kamera yavaşlamadan kaç tane açılabilir?
- **Yöntem:** Yalın'ın Mac'i (M5, 10 çekirdek, 16 GB). Tam simülasyonlar (kamera, etiket tanıma, SLAM, `move_base`, alçak lazer; robot
  yerinde döner) birer birer eklenir, her adımda 15 s ölçülür: simülasyon hızı (RTF), kamera hızı, işlemci, bellek
  (`D-19_paralel/yuk_testi.sh`). Boş bellek ya da boş işlemci %30'un altına, RTF 0.9'un altına inerse ya da Mac ısınıp yavaşlarsa
  hepsi kapanır.
- **Beklenti (2026-12-14, deneyden önce; hafif simülasyonların 6'sı birlikte RTF 0.99, ~3.6 çekirdek, ~2 GB idi):**
  1. 3 tam simülasyon RTF en az 0.95 ve kamera tek simülasyondakinin en az %90'ı ile çalışır.
  2. Sınır 4-5'te gelir; ilk yetmeyen işlemci olur.
- **Karar kuralı:** Aynı anda en çok, RTF en az 0.95 ve kamera en az %90 kalan en büyük sayı kadar simülasyon açılır.
- **Sonuç** (`D-19_paralel/mac.csv`):

  | Tam simülasyon | En düşük RTF | En düşük kamera hızı | Simülasyonların işlemcisi | Simülasyonların belleği | Boş işlemci | Boş bellek |
  |---|---|---|---|---|---|---|
  | 1 | 1.00 | 8.3 Hz | 1.2 çekirdek | 1.1 GB | %76 | %68 |
  | 2 | 0.99 | 8.0 Hz | 2.3 | 1.6 GB | %64 | %64 |
  | **3** | 0.99 | 8.1 Hz | 3.9 | 2.2 GB | %50 | %62 |
  | 4 | 0.99 | 7.9 Hz | 5.4 | 3.1 GB | %28 | %59 |
  | 5 | 0.97 | 7.3 Hz | 7.1 | 3.3 GB | %10 | %56 |

  İki beklenti de tuttu: 3 tanesi yavaşlamadan çalışıyor, sınır 4-5'te ve işlemciden geliyor.
- **Karar:** Karar kuralına göre 4 de olur, ama orada boş işlemci %30'un altına iniyor ve testte hedefe sürüş yok. Yalın'ın isteği
  bilgisayarın zorlanmaması; bu yüzden Mac'te aynı anda **3 tam simülasyon**.
- **Not:** 4'te boş işlemci ilk ölçümde %28, durma kontrolünde %30'un üstünde çıktığı için script 5'e geçti. Ölçüm anlık oynuyor.

- **Düzeltme (2026-12-14):** Script bittiğini yazdığı hâlde 5 simülasyon ~5 dakika daha açık kaldı (kapanmaları için 8 s beklemek
  yetmedi); elle kapatıldılar, script düzeltildi. D-19 sayılarını etkilemez; `mac_sur_yanakaygan_1.2`nin ilk ölçümleri bu yük altındaydı.

## D-20: Düzeltilmiş tekerlek sürtünmesiyle yol bulma

- **Soru:** D-17'de ve sonrasında robotun takılmasının sebebi, D-18'de bulunan düzensiz dönüş mü?
- **Yöntem:** Mac, karanlık tünel, SLAM, alçak lazer, filtre yok, `move_base` ayarları aynı (`min_vel_theta` 0.3). Tek fark robot modeli:
  `eski` (Husky'nin kendisi) ve `yeni` (yana sürtünme 0.3, `fdir1` dingil boyunca, `wheel_separation_multiplier` 1.2;
  `D-18_donus_hizi/tekerlek/husky_yanakaygan.urdf.xacro`). Her modelle yerleşim 1-5, toplam 10 tur, aynı anda en çok 3
  (`calistir.sh`). Ön kontrol: 1.2 ile ilk ölçümlerde pay %100-108 (`D-18_donus_hizi/mac_sur_yanakaygan_1.2`).
- **Beklenti (2026-12-14, deneyden önce):**
  1. `yeni` ile 5 turun en az 4'ü tamamlanır, `eski` ile en çok 3'ü.
  2. `yeni` ile eğim hep 5°'den az (robot kimsenin üstüne çıkmaz).
  3. `yeni` ile `map`'e göre ortalama kazazede hatası 0.15 m'den az ve odometri hatası `eski`den küçük.
  4. Risk: boş plan sorunu ("empty transformed plan") sürtünmeyle ilgili olmayabilir ve `yeni`de de çıkabilir.
- **Sonuç** (`sonuc.txt`, `ozet.py`; 2026-12-14 02:34-02:49):

  | Model | Tamamlanan | Kazazede | Ortalama / en büyük hata | Odometri RMS | SLAM RMS | En çok eğim |
  |---|---|---|---|---|---|---|
  | `yeni` | 5/5 | 15/15 | 0.085 / 0.25 m | 0.27 m | 0.10 m | 0.0° |
  | `eski` | 5/5 | 15/15 | 0.091 / 0.26 m | 0.46 m | 0.11 m | 3.0° |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | `yeni` en az 4/5, `eski` en çok 3/5 | Yarısı: `yeni` 5/5, ama **`eski` de 5/5** |
  | 2 | `yeni` ile eğim 5°'den az | Evet (0°) |
  | 3 | `yeni` ile ortalama hata 0.15 m'den az, odometri `eski`den iyi | Evet |
  | 4 | Boş plan `yeni`de de çıkabilir | Evet: 2-5 kez, robotu durdurmadı; `eski` yerleşim 5'te 208 kez, 2 kurtarma hareketiyle devam etti |

- **Yorum:** Takılmanın sebebinin düzensiz dönüş olduğu **gösterilemedi**; aynı ayarla deneme 6'da (D-17 sonrası) yerleşim 2'de yatan
  eski model bu sefer orayı tamamladı, yani sonuç turdan tura değişiyor. Yeni modelin odometrisi beş yerleşimin dördünde daha iyi.
  Tamamlanma farkı için daha çok yerleşim gerekli (D-21).
- **Not:** Uzaklık ölçüsüne göre (`D-17_move_base/uzaklik.py`) iki modelde de gövde, kişinin sınır kutusuna bazen giriyor (en çok 0.24 m,
  `yeni` yerleşim 3). Kutu, kişinin kendisinden büyüktür; eğim 0° olduğu için üstüne çıkmadı, ama pay az.

## D-21: Aynı karşılaştırma, hiç kullanılmamış 10 yerleşimde

- **Soru:** Yeni tekerlek modeli yol bulmada gerçekten fark ediyor mu? Ayarlar sadece bildiğimiz yerleşimlerde mi çalışıyor?
- **Yöntem:** D-20'nin aynısı, yerleşim 21-30 (daha önce hiç kullanılmadı), iki model, 20 tur, aynı anda 2 (`paralel.sh`,
  `D-21_yeni_yerlesimler/ayarlar.txt`).
- **Beklenti (2026-12-14, deneyden önce):**
  1. `yeni` en az 9/10, `eski` en az 7/10 tamamlar; `yeni` `eski`den az tamamlamaz.
  2. `yeni` ile odometri RMS'i `eski`den küçük (10 yerleşimin en az 7'sinde).
  3. `yeni` ile eğim hep 2°'den az.
  4. İki modelde de bulunan kazazede en az 28/30, ortalama hata 0.15 m'den az.
- **Karar kuralı:** 1 ve 2 tutarsa yeni model takıma önerilir (K-031'den sonraki kayıt); tutmazsa Husky'nin kendi modeli kalır.
- **Sonuç** (`D-21_yeni_yerlesimler/sonuc.txt`; boş işlemci ortalama %67):

  | Model | Tamamlanan | Kazazede | Ortalama / en büyük hata | Odometri RMS | SLAM RMS | En çok eğim |
  |---|---|---|---|---|---|---|
  | `yeni` | **7/10** | 28/30 | 0.061 / 0.16 m | 0.27 m | 0.08 m | 18.2° (tur 30, yarıda) |
  | `eski` | **5/10** | 24/30 | 0.091 / 0.28 m | 0.41 m | 0.15 m | 2.6° |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | `yeni` en az 9/10, `eski` en az 7/10 | **Hayır**, ikisi de altında; `yeni` yine de daha çok tamamladı |
  | 2 | `yeni` odometri RMS'i en az 7 yerleşimde küçük | 10'da 7: evet |
  | 3 | `yeni` ile eğim 2°'den az | 9 turda 0°, tur 30'da **hayır** (18.2°) |
  | 4 | En az 28/30, ortalama hata 0.15 m'den az | `yeni` evet, `eski` **hayır** (24/30, yarıda kalan turlar yüzünden) |

- **Yarıda kalmanın iki ayrı sebebi** (`bos_plan.py`; hepsinde son mesaj "move_base gave up"):
  1. **Boş plan.** 20 turun 12'sinde ~10 s'lik bloklar; kaya yığınının yanında ya da köşede. 10 s sonra costmap temizlenince çoğu kez
     geçiyor, `eski` 22 ve 28'de tur bitti. **Sebep kanıtlandı** (yerleşim 24 tekrarı, `yakalama/24/empty_3.npz`, `yakala.py`): navfn'in
     planı 3201 nokta, yani izin verilen adım sınırı (4 x 800 hücre), hepsi hedefin çevresinde, robota en yakını 8.7 m. `calcPath` hedefin
     yanında döngüye giriyor; `NavfnROS::getPlanFromPotential` onun başarısızlığına bakmadan yarım yolu veriyor (navfn kaynak kodu,
     `navfn_ros.cpp`); yerel haritaya giren nokta olmayınca DWA "empty transformed plan" diyor.
  2. **Uçta sıkışma.** 6 turda (`eski` 23, 24, 29; `yeni` 21, 28, 30) dönüşe başlarken uç duvarın ya da kazazedenin yanında "DWA planner failed to
     produce path". Robot geri gidemediği için (`min_vel_x: 0`) dar yerden çıkamıyor (tahmin).
- **Karar kuralına göre** yeni model önerilmez: 1. beklenti tutmadı. Ama başarısızlıkların sebebi model değil; önce ikisi düzeltilip
  (D-22) sonra tekrar bakılacak. Denemelerde yeni model kullanılmaya devam eder: odometri ve SLAM hatası daha küçük.

## D-22: Başka global planlayıcı ve geri gidebilme

- **Soru:** D-21'deki iki sebep düzeltilince robot turları tamamlıyor mu?
- **Yöntem:** Yeni tekerlek modeli, D-21'in aynı 10 yerleşimi (21-30), iki ayar (`D-22_planlayici/`): `plan` = navfn yerine
  `global_planner/GlobalPlanner` (Dijkstra, `use_grid_path`: yol hücreden hücreye, döngüye giren gradyan adımı yok);
  `geri` = aynısı + `min_vel_x: -0.2`. Karşılaştırma: D-21 `yeni` (7/10). Sıkışma anları `yakala.py` ile kaydedilir.
- **Beklenti (2026-12-14, deneyden önce):**
  1. İki ayarda da ~10 s'lik boş plan bloğu hiç olmaz.
  2. `plan` en az 7/10, `geri` en az 9/10 tamamlar.
  3. `geri`de "DWA failed" yüzünden yarıda kalan tur en çok 1.
  4. Kazazede ve hata D-21 `yeni`den kötü olmaz (28/30; 0.06 m).
- **Sınır:** Bu yerleşimler artık ayar için kullanıldı; seçilen ayar yeni yerleşimlerde doğrulanmalı.
- **Sonuç** (`D-22_planlayici/sonuc.txt`; boş işlemci ortalama %67, en az %39):

  | Ayar | Tamamlanan | Kazazede | Ortalama / en büyük hata | Odometri RMS | SLAM RMS | Ortalama süre |
  |---|---|---|---|---|---|---|
  | D-21 `yeni` (navfn) | 7/10 | 28/30 | 0.061 / 0.16 m | 0.27 m | 0.08 m | - |
  | `plan` | **9/10** | 29/30 | 0.062 / 0.20 m | 0.29 m | 0.07 m | 193 s |
  | `geri` | **7/10** | 24/30 | 0.080 / 0.19 m | 0.72 m | 0.33 m | 238 s |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | Boş plan bloğu olmaz | Evet, 20 turda 0 |
  | 2 | `plan` en az 7/10, `geri` en az 9/10 | `plan` evet, `geri` **hayır** |
  | 3 | `geri`de yarıda kalan en çok 1 | **Hayır**, 3 tur (23, 29, 30) |
  | 4 | Kazazede ve hata kötüleşmez | `plan` evet, `geri` **hayır** |

- **Geri gidebilme bırakıldı:** odometri ve SLAM hatasını büyüttü (tur 27'de SLAM 2.5 m kaydı), daha az tur tamamlandı. Sebebi araştırılmadı.
- **Yeni sorun:** `GlobalPlanner` her turda 65-300 satır "NO PATH!" yazıyor, yol açıkken de; 5 s üst üste olunca kurtarma hareketi başlıyor, robot
  bekliyor. `plan` 30 "Failed to find a valid plan" ile bitti. **Sebep:** varsayılan ayarda (`old_navfn_behavior: false`) arama,
  robotun hücresi yerine komşu dört hücreye, robotun hücre içindeki yerine göre farklı başlangıç değerleri yazıyor (`dijkstra.cpp`,
  `setPreciseStart`); en küçük değer robotun hücresinde değilse yolu geri izleyen kod (`grid_path.cpp`) robotun hücresine hiç uğramadan
  dönüp duruyor ve sınırı aşınca vazgeçiyor (kaynak: github.com/ros-planning/navigation, `noetic-devel`).
- **Simülasyonsuz doğrulama** (`D-22_planlayici/yol_yok/`): planlayıcının kendi kaynak dosyaları, kaydedilen 4 haritada, robot hücre içinde 400
  farklı yerdeyken çalıştırıldı. Varsayılan ayar 155-210 yerde yol bulamadı; `old_navfn_behavior: true` **hiçbirinde** başarısız olmadı.
  Sınır: kaydedilen anlık konum, planın yapıldığı andaki konumla birebir aynı değil (robot hareket halinde); bu yüzden tek tek anlar değil oran
  gösterildi.

## D-23: Düzeltilmiş planlayıcı, hiç kullanılmamış 10 yerleşimde

- **Soru:** D-22'nin `plan` ayarı `old_navfn_behavior: true` ile yeni yerleşimlerde de çalışıyor mu?
- **Yöntem:** D-22 `plan` + bu tek değişiklik, yerleşim 41-50 (hiç kullanılmadı), yeni tekerlek modeli, aynı anda 2
  (`D-23_planlayici_dogrulama/`).
- **Beklenti (2026-12-14, deneyden önce):**
  1. "NO PATH!" hiç çıkmaz.
  2. En az 9/10 tur tamamlanır.
  3. En az 28/30 kazazede, ortalama hata 0.10 m'den az; eğim 2°'den az.
- **Karar kuralı:** Üçü de tutarsa bu ayar ana `planners.yaml`'a geçer ve keşif denemeleri onunla yapılır.
- **Sonuç** (`D-23_planlayici_dogrulama/sonuc.txt`; boş işlemci ortalama %70, en az %56):

  | Tamamlanan | Kazazede | Ortalama / en büyük hata | Odometri RMS | SLAM RMS | Ortalama süre | Kurtarma hareketi |
  |---|---|---|---|---|---|---|
  | **10/10** | 28/30 | 0.072 / 0.25 m | 0.32 m | 0.09 m | 190 s | 0 |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | "NO PATH!" hiç çıkmaz | Evet, 10 turda 0 (D-22'de tur başına 65-300) |
  | 2 | En az 9/10 tur | Evet |
  | 3 | 28/30, hata 0.10 m'den az, eğim 2°'den az | Kazazede ve hata evet; **eğim hayır:** yerleşim 50'de 13.4° |

- **Yerleşim 50'de robot kişinin ayağına bastı:** dönüşte (139. s, (10.7, 5.0)) ön sol köşe kazazede 1'in kutusuna 0.12 m girdi, 1.5 s eğildi,
  devam etti. Aynı köşe D-17 sonrası deneme 6'da da sorundu. Alçak lazerin ayağı o anda haritada tutup tutmadığı bilinmiyor; `yakala.py` artık 2°'den
  büyük eğimde haritaları ve alçak lazeri kaydediyor.
- **Bulunamayan 2 kazazede** (yerleşim 44 ve 45, hep sol duvar): robot yanından geçti, kamera o yöne bakmadı.
- **Karar kuralına göre** ayar henüz ana `planners.yaml`'a geçmiyor: eğim beklentisi tutmadı. Eğilme navfn ile de vardı (D-21, 18.2°), yani
  büyük ihtimalle planlayıcıdan değil (kanıtlanmadı). Keşif denemeleri bu ayarı argüman olarak kullanır; ana ayar, kişiye basma sorunu
  çözülünce değişir.

## D-24: İlk keşif, L tünel

- **Soru:** Robot hedef verilmeden tüneli kendisi keşfedip girişe dönebiliyor mu (`explore_lite` + `mission_manager`)? Kazazedeleri buluyor mu?
- **Yöntem:** `run_victim_experiment --explore --low-laser --slam --round-trip`, D-23'ün ayarları (yeni tekerlek modeli, düzeltilmiş planlayıcı),
  yerleşim 51-56 (hiç kullanılmadı), aynı anda 2. Önce 51-52 (program hatalarını görmek için), sonra kalanlar.
- **Yöntemin kaynağı:** bilinen boş alanla bilinmeyen arasındaki sınıra gitmek (frontier), Yamauchi 1997, doi.org/10.1109/CIRA.1997.613851;
  paket: wiki.ros.org/explore_lite. İki ders kitabında bulunamadı.
- **Beklenti (2026-12-14, deneyden önce):**
  1. Robot her turda kendisi başlar, keşfi bitirir ve girişe (0.5 m içinde) döner: en az 5/6.
  2. Tünel zemininin en az %90'ı haritada olur.
  3. **Kazazedeler D-23'ten az bulunur** (18'in en çok 13'ü): SLAM 15 m uzağı haritalıyor, etiket ~5 m'den okunuyor; robot ikinci kolun ucuna
     gitmeden "keşif bitti" diyebilir.
- **Karar kuralı:** 3 tutarsa sonraki deney "kameranın gördüğü yer" haritasıyla keşif olur.
- **Sonuç, yerleşim 51-52** (kalan dördü D-25'in `temel` ayarı olarak çalıştırıldı):

  | Yerleşim | Keşif bitti | Sonuç | Kazazede | En büyük hata | Haritadaki zemin | Eğim |
  |---|---|---|---|---|---|---|
  | 51 | 269 s | eve döndü, 297 s | 3/3 | 0.10 m | %97 | 0° |
  | 52 | 294 s | **dönemedi** (sütunun yanında) | 3/3 | 0.18 m | %96 | 0° |

- **Beklentiler (iki turla, kesin değil):** 1 yarısı, 2 evet, 3 şimdilik **hayır**: 6/6 kazazede. Robot ikinci kolun ucuna hiç gitmedi
  (en uzak y = 5.3 ve 7.9 m), kamera yine de gördü.
- **Görülen iki sorun:**
  1. **Ulaşılamayan hedefler.** `explore_lite` hedef olarak sınırın ağırlık merkezini veriyor (`explore.cpp`). Sandıkla duvar arasındaki gölge de
     sınır sayılıyor, merkezi robotun sığmadığı yerde kalıyor. Her biri ~40 s (3 kurtarma adımı, iki kez 360° dönüş) sürüyor.
  2. **Sıkışma.** Yerleşim 52'de ön sağ köşe sütuna birkaç cm kala kaldı (`yakalama/kesif_52/`): dönüş de ileri gidiş de çarpışma sayılıyor, geri
     gidiş kapalı. 3 eve dönüş denemesi de aynı yerde bitti.

## D-25: Keşifte çabuk vazgeçme, geri çıkma, küçük gölgeleri saymama

- **Soru:** D-24'ün iki sorunu düzelince robot daha çabuk ve her seferinde eve dönüyor mu? Kazazede kaybı oluyor mu?
- **Yöntem:** Yerleşim 51-56, üç ayar, 18 tur, aynı anda 2 (`D-25_kesif_hizli/`):
  - `temel`: D-24'ün aynısı
  - `hizli`: yol bulamayınca 5 s yerine 2 s bekler, kurtarmada 360° dönüş yok; sıkışınca, yerel haritada arkası boşsa, 0.4 m geri çıkar
    (`mission_manager`, `back_up.py`; kaydedilen sıkışma anında "sıkıştı, arkası boş" diyor)
  - `buyuk`: `hizli` + 1.5 m'den kısa sınırlar hedef sayılmaz (varsayılan 0.75 m)
- **Beklenti (2026-12-14, deneyden önce):**
  1. `hizli` ve `buyuk` en az 5/6 turda eve döner; `temel` daha az.
  2. Ortalama süre: `temel` ~300 s, `hizli` 200 s'den az, `buyuk` 150 s'den az.
  3. `buyuk` en az kazazede bulur (360° dönüş ve gölgelere gitme yok); `hizli` `temel`den en çok 1 eksik.
- **Karar kuralı:** En çok eve dönen ayar seçilir; eşitse en çok kazazede bulan, o da eşitse en kısa süren.
- **Sonuç** (boş işlemci ortalama %63, en az %46):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Ortalama süre | En çok eğim |
  |---|---|---|---|---|---|
  | `temel` | 2/6 | 14/18 | 0.045 / 0.11 m | 244 s | 0° |
  | `hizli` | **6/6** | **18/18** | 0.061 / 0.17 m | 215 s | 0° |
  | `buyuk` | 3/6 | 17/18 | 0.061 / 0.22 m | 148 s | 0.2° |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | `hizli` ve `buyuk` en az 5/6, `temel` daha az | `hizli` evet, `buyuk` **hayır** |
  | 2 | Süre ~300 / <200 / <150 s | `temel` 244, `hizli` 215 (**hayır**), `buyuk` 148 (evet) |
  | 3 | `buyuk` en az kazazede bulur; `hizli` en çok 1 eksik | **Hayır**, en azı `temel` (yarıda kaldığı için); `hizli` hepsini buldu |

- **Karar kuralına göre `hizli` seçilir.** Ama 6/6'nın bir kısmı şans olabilir: `buyuk` aynı geri çıkma kodunu kullandığı halde 51, 54 ve 56'da
  sütunun önünde kaldı ve hiç geri çıkmadı. **Sebep:** "sıkıştı" sınırı 0.12 m idi, robot engele 0.12-0.20 m kala duruyor. Sınır 0.25 m
  yapıldı; D-24 ve D-25'te kaydedilen 9 uzun sıkışmanın (`nopath_110`) 9'unda kural artık "sıkıştı, arkası boş" diyor.

## D-26: Düzeltilmiş geri çıkma, hiç kullanılmamış 6 yerleşim

- **Yöntem:** D-25'in `hizli` ve `buyuk` ayarları, geri çıkma sınırı 0.25 m, yerleşim 57-62, L tünel, 12 tur (`D-26_kesif_geri_cikma/`).
- **Beklenti (2026-12-14, deneyden önce):** (1) İki ayar da en az 5/6 eve döner. (2) `hizli` en az 16/18, `buyuk` en az 15/18 kazazede.
  (3) `buyuk` daha kısa sürer. (4) Eğim 2°'den az.
- **Karar kuralı:** D-25'teki ile aynı.

- **Sonuç** (`D-26_kesif_geri_cikma/ozet.txt`; boş işlemci ortalama %64, en az %39):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Haritadaki zemin | En çok eğim |
  |---|---|---|---|---|---|---|
  | `hizli` | 6/6 | 14/18 | 0.075 / 0.16 m | 219 s | %90 | 0° |
  | `buyuk` | 5/6 | 13/18 | 0.067 / 0.15 m | 162 s | %84 | 0.2° |

  Beklentiler: 1 evet, 2 **hayır** (en az 16 ve 15 bekleniyordu), 3 evet, 4 evet.
- **Erken dönüş:** `hizli` 61, `buyuk` 57 ve 61 ikinci kola hiç girmeden "keşif bitti" dedi (zeminin %60'ı). Robot kaya yığınının arkasındaki
  gölgeye girip sıkışıyor; sıkışıkken `move_base` her hedefi iptal ediyor, `explore_lite` hepsini (açık ikinci kol dahil) bir daha gidilmeyecekler
  listesine yazıyor. Geri çıkma ancak keşif bittikten sonra çalışıyordu.
- **Düzeltme:** `mission_manager` artık `move_base` 1.5 s boyunca hareket bulamayınca, hedef iptal olmadan (5 s) geri çıkıyor. Komut `back_up/cmd_vel`
  ile gidiyor; `twist_mux`ta `cmd_vel`den öncelikli, klavyeden sonra (`me48b_bringup/config/twist_mux.yaml`).

## D-27: Kavşaklı sahte mağara

- **Soru:** Keşif iki kavşak, iki çıkmaz, dar geçit (2.2 m) ve oda olan bir yerde de çalışıyor mu?
- **Yöntem:** `test_cave` dünyası (`make_test_cave.py`; duvarlar eğri büğrü, zemin düz), D-26'nın iki ayarı, yerleşim 1-4, 8 tur
  (`D-27_kesif_magara/`). Dünya ilk kez simülasyonda kullanılıyor. Süre sınırı 600 s, sonra robot eve döner.
- **Beklenti (2026-12-14, deneyden önce):** (1) Tünelden kötü olur: ayar başına en az 2/4 eve döner. (2) Zeminin en az %85'i haritada.
  (3) Kazazedelerin en az 8/12'si; `buyuk` `hizli`den az bulur. (4) Eksik kazazedelerin sebebi çoğunlukla kameranın o yöne bakmaması olur.
- **Karar kuralı:** 3 tutmazsa ya da 4 tutarsa sıradaki iş "kameranın gördüğü yer" haritası.
- **Sonuç** (`D-27_kesif_magara/ozet.txt`; boş işlemci ortalama %61, en az %49):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Haritadaki zemin | En çok eğim |
  |---|---|---|---|---|---|---|
  | `hizli` | **4/4** | **12/12** | 0.066 / 0.13 m | 469 s | %98 | 1.2° |
  | `buyuk` | 4/4 | 10/12 | 0.070 / 0.20 m | 375 s | %88 | 0° |

  Beklentiler: 1 evet, 2 evet, 3 evet, 4 **hayır** (eksik 2 kazazede, robotun hiç gitmediği sağ taraftaydı: `buyuk` 3, zemin %59).
- **Karar kuralına göre** "kameranın gördüğü yer" haritası şimdilik gerekmiyor; ayar olarak `hizli` seçildi. **Sınır:** 4 yerleşim, düz zemin,
  kendi yaptığımız mağara; asıl maden dünyası daha zor olacak.

## D-28: Hedef iptal olmadan geri çıkma, L tünel

- **Yöntem:** `hizli` ayarı + D-26'daki düzeltme (`erken`), 12 tur: yerleşim 57-62 (D-26 ile aynı, karşılaştırma) ve 63-68 (hiç kullanılmadı).
- **Beklenti (2026-12-14, deneyden önce):** (1) 12 turun en az 11'i eve döner. (2) Zeminin %80'inden azını gören tur kalmaz. (3) 57-62'de en az
  16/18 kazazede (D-26: 14), 63-68'de en az 15/18. (4) Eğim 2°'den az.

- **Sonuç** (`ozet.txt`; boş işlemci ortalama %65, en az %42): eve dönen **12/12**, kazazede 29/36, hata 0.083 / 0.26 m, süre 193 s, zemin %90, en çok eğim 11.5°.

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | En az 11/12 eve döner | Evet |
  | 2 | Zeminin %80'inden azını gören tur yok | **Hayır:** 61 ve 65 (%60) |
  | 3 | 57-62'de en az 16/18, 63-68'de en az 15/18 | 14/18 **hayır**, 15/18 evet |
  | 4 | Eğim 2°'den az | **Hayır:** 66'da 11.5° |

- **Erken dönüş sürüyor:** robot geri çıkınca yine kaya ile duvar arasındaki dar yeri hedef alıyor. Kayıtlı haritalarda denendi: duvar ve engeller
  0.4 m büyütülünce bu hedefler kayboluyor, açık ikinci kol (3.0 m yerine 2.3 m uzunlukta) kalıyor.
- **Bulunamayan 7 kazazedenin** 4'ü bu iki turda; 3'ü ikinci kolun sol duvarında, robot 1.2-1.5 m yanından geçti ama kamera o yöne bakmadı.
- **Ayağa basma** (`cizim/ayak_ve_isaretler.png`; siyah: robot, kırmızı nokta: alçak lazer, pembe: haritadaki engel, yeşil/mavi: kişinin
  gerçek bacakları): iki olayda da ayak robotun ön köşesinde, lazerin görüş sınırında (±86°), ve ayağın son 10-20 cm'si haritada işaretli değil.
  Ayak en uzağa tam lazer yüksekliğinde uzanıyor (0.15-0.25 m), yani lazerin altında kalmıyor. İşaretin neden eksik olduğu kanıtlanmadı
  (tahmin: yanından geçen ışınlar siliyor).
- **Yeni ölçü** (`docs/experiments/kisi_mesafe.py`): gövde ile gerçek bacaklar arasındaki en küçük mesafe. D-23 ve D-25...D-29'un 66 turunun **11'inde
  5 cm'den az**; eğim bunların çoğunu göstermiyor.

## D-29: Aynı ayar, sahte mağara

- **Yöntem:** `erken`, yerleşim 5-10 (hiç kullanılmadı), 6 tur.
- **Beklenti (2026-12-14, deneyden önce):** (1) En az 5/6 eve döner. (2) En az 15/18 kazazede. (3) Zeminin en az %90'ı. (4) Eğim 2°'den az.
- **Karar kuralı (D-28 ve D-29):** 1 ve 2 ikisinde de tutarsa bu ayar ana ayar olarak önerilir.
- **Sonuç** (`ozet.txt`; boş işlemci ortalama %61, en az %41): eve dönen **6/6**, kazazede 15/18, hata 0.079 / 0.22 m, süre 459 s, zemin %98, en çok eğim
  14.7° (yerleşim 6, ayağa basma). Beklentiler: 1, 2, 3 evet, 4 **hayır**.
- **Karar kuralı:** D-28'de 2. beklenti tutmadı, ayar henüz önerilmiyor.

## D-30: Robotun sığmadığı yerler kapalı, kişilere daha uzak; L tünel

- **Yöntem:** İki ayar, yerleşim 61, 65, 66 (D-28'de sorunlu) ve 69-73 (hiç kullanılmadı), 16 tur:
  - `harita`: D-28 `erken` + `explore_lite` artık `/map` yerine `/explore_map` kullanıyor: engeller 0.4 m büyütülmüş (`explore_map`)
  - `guvenli`: `harita` + alçak lazer engel siler değil, sadece ekler; yerel haritada robotun çevresindeki pay 0.05 yerine 0.12 m
- **Beklenti (2026-12-14, deneyden önce):** (1) İki ayar da 8/8 eve döner. (2) Zeminin %80'inden azını gören tur yok. (3) `guvenli`de kişiye 5 cm'den
  çok yaklaşan tur 0, `harita`da en az 1. (4) Her ayar en az 20/24 kazazede. (5) `guvenli` daha çok sıkışır, biraz daha uzun sürer.
- **Karar kuralı:** 1 ve 2 tutan ayarlardan kişiye daha az yaklaşan seçilir.

- **Sonuç** (`ozet.txt`; boş işlemci ortalama %61, en az %33):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Zemin | Kişiye dokunma | 5 cm'den çok yaklaşma |
  |---|---|---|---|---|---|---|---|
  | `harita` | 8/8 | 16/24 | 0.050 / 0.14 m | 156 s | %90 | 0 | 1 |
  | `guvenli` | 8/8 | 17/24 | 0.059 / 0.17 m | 200 s | %89 | 0 | 1 |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | 8/8 eve döner | Evet |
  | 2 | Zeminin %80'inden azını gören tur yok | **Hayır:** `harita` 61 (%61), `guvenli` 69 ve 72 (%67) |
  | 3 | `guvenli`de 5 cm'den çok yaklaşan 0, `harita`da en az 1 | `guvenli` **hayır** (69: 0.05 m'nin hemen altı), `harita` evet |
  | 4 | Her ayar en az 20/24 kazazede | **Hayır** (16 ve 17) |
  | 5 | `guvenli` daha çok sıkışır, daha uzun sürer | Evet (12'ye karşı 8 geri çıkma, 200'e karşı 156 s) |

- **Karar kuralına göre hiçbir ayar seçilmedi:** 2. beklenti ikisinde de tutmadı.
- **Erken dönüşün kalan sebebi:** `guvenli` 69 ve 72'de robot köşede (8.2, 0.7), hedefe yol bulunamıyor ("Failed to get a plan"), `explore_lite` ikinci
  kolu listeden siliyor. Hedef, sınırın ağırlık merkezi; merkez duvara ya da kişiye yakın düşebiliyor (bu iki turda hedefin tam yeri kaydedilmedi, tahmin).
  `harita` 61'de robot kaya yığınının yanında (4.1, 0.8) sıkıştı.
- **Bulunamayan kazazedeler** (D-30 ve D-31'de 17): 8'i hiç kamera görüşüne girmedi, 5'i 2-4 s, 4'ü 5-14 s girdi (5 m ve ±27° içinde; duvarın arkasında
  kalma hesaba katılmadı). Robot haritaya bakıp "burası bitti" diyor, kamera oraya bakmamış oluyor.

## D-31: Aynı iki ayar, sahte mağara

- **Yöntem:** Yerleşim 6 (D-29'da ayağa basılan) ve 11-13 (hiç kullanılmadı), 8 tur.
- **Beklenti (2026-12-14, deneyden önce):** (1) Her ayar 4/4 eve döner. (2) Dar geçit (2.2 m) büyütülmüş haritada da açık kalır, zeminin en az %90'ı.
  (3) `guvenli`de kişiye 5 cm'den çok yaklaşan tur 0. (4) Her ayar en az 10/12 kazazede.
- **Sonuç** (`ozet.txt`; boş işlemci ortalama %63, bir kez %12'ye indi: Mac o sırada kullanılıyordu):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Zemin | Kişiye dokunma | 5 cm'den çok yaklaşma |
  |---|---|---|---|---|---|---|---|
  | `harita` | 4/4 | 11/12 | 0.086 / 0.17 m | 429 s | %98 | 0 | 0 |
  | `guvenli` | 4/4 | 11/12 | 0.087 / 0.18 m | 487 s | %98 | 0 | 0 |

  Beklentilerin dördü de tuttu.
- **D-30 ve D-31 birlikte:** 24 turun 24'ü eve döndü, kimseye dokunulmadı, 2 turda 5 cm'den çok yaklaşıldı (önceki 66 turda 11). Fark küçük sayılarla, kesin değil.

## D-32: Kendi keşif programımız (K-032) ve hazır `explore_lite` yan yana; L tünel

- **Ön denemeler** (yerleşim 61, `D-32_kendi_kesif/deneme` ve `deneme2`; sonuçlara katılmaz, program bunlarla düzeltildi): 2/2 eve döndü, 3/3 ve 3/3
  kazazede, kamera zeminin %97 ve %96'sını gördü, 244 ve 359 s. Birkaç hedefe "ulaşılamadı" dendi: robot hedefe varmış ama orada dönmesi reddedilmiş
  ("Rotation cmd in collision"). Kayıtlara göre (`deneme2/yakalama`, `turn_*.npz`) duvara 0.50-0.66 m kalmış. Hedef duvardan 0.70 m uzakta seçiliyordu,
  ama `move_base` 0.25 m önce "vardım" diyebiliyor; dönerken gereken yer 0.67 m. Düzeltme: önce 0.95 m boşluklu yerler, dar yerler en son; yerel haritadaki
  engeller de (ör. alçak lazerin gördüğü bacak) hesaba katılıyor.
- **Yöntem:** İki ayar, yerleşim 74-81 (hiç kullanılmadı, ikisi de aynı yerlerde), 16 tur. Kazazedeye daha az yaklaşmak için ikisinde de alçak lazer
  yerel haritadan engel silmiyor.
  - `hazir`: `explore_lite`, D-30'daki en iyi hali (robotun sığmadığı yerler kapalı)
  - `kendi`: `view_planner.py` + `own_explorer.py`; robot hedefte bakılacak yöne döner (`yaw_goal_tolerance` 0.3)
- **Beklenti (2026-12-14, deneyden önce):** (1) İki ayar da 8/8 eve döner. (2) `kendi` en az 22/24 kazazede bulur, `hazir` en fazla 18/24. (3) `kendi`de
  kamera her turda zeminin en az %90'ını görür; `hazir`da en az bir turda %80'in altında kalır. (4) `kendi` daha uzun sürer, ama ortalama 400 s'nin altında.
  (5) Kimseye dokunulmaz.
- **Karar kuralı:** 1 ve 5 tutar, `kendi` iki dünyada toplamda `hazir`dan daha çok kazazede bulursa K-032 "Geçerli" olur, varsayılan `kendi` kalır.

- **Sonuç** (boş işlemci ortalama %65, en az %38; kamera payı iki program için de `kamera_payi.py` ile, gerçek yoldan hesaplandı):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Yol | Kameranın gördüğü zemin | Kişiye dokunma | 5 cm'den çok yaklaşma |
  |---|---|---|---|---|---|---|---|---|
  | `hazir` | 8/8 | 23/24 | 0.066 / 0.14 m | 194 s | 38 m | %71-94 | 0 | 0 |
  | `kendi` | 8/8 | 24/24 | 0.070 / 0.20 m | 331 s | 65 m | %95-98 | **1** | 2 |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | İkisi de 8/8 eve döner | Evet |
  | 2 | `kendi` en az 22/24, `hazir` en fazla 18/24 | `kendi` evet; `hazir` **hayır**, 23/24: beklediğimizden çok daha iyi |
  | 3 | `kendi`de kamera en az %90; `hazir`da bir turda %80'in altı | Evet (78: %71) |
  | 4 | `kendi` ortalama 400 s'nin altında | Evet |
  | 5 | Kimseye dokunulmaz | **Hayır:** `kendi` 76, eve dönüşte, 15.7° eğim |

- **Dokunma:** Keşif bitmişti, robot eve dönüyordu; (9.2, -0.6)'da 35° dönüp bacağın üstünden geçti. O anda yerel haritada engel
  robotun gövdesine ~10 cm uzakta görünüyordu; bacağın son 10-20 cm'sinin haritaya girmemesi bilinen, çözülmemiş sorun. Keşif programının seçtiği bir hedef değil, ama program robotu daha uzun dolaştırdığı için kişilerin
  yanından daha sık geçiriyor.
- **Neden yavaş:** Keşfin sonunda kalan ufak parçalar (0.7-0.9 m2) için tünelin öbür ucuna gidiyor; 90 s sınırı 20 m'ye yetmediği için yarıda
  vazgeçip yenisini seçiyor. 76'da bu yüzden yol 95 m oldu.

## D-33: Aynı karşılaştırma, sahte mağara

- **Yöntem:** Yerleşim 14-17 (hiç kullanılmadı), 8 tur, ayarlar D-32 ile aynı.
- **Beklenti (2026-12-14, deneyden önce):** (1) İki ayar da 4/4 eve döner. (2) `kendi` en az 11/12 kazazede, `hazir` 10-12/12 (mağarada zaten iyiydi).
  (3) `kendi`de kamera her turda zeminin en az %90'ını görür. (4) `kendi` 900 s sınırına takılmaz. (5) Kimseye dokunulmaz.
- **Sonuç** (boş işlemci ortalama %62, en az %29):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Yol | Kameranın gördüğü zemin | Kişiye dokunma |
  |---|---|---|---|---|---|---|---|
  | `hazir` | 4/4 | 12/12 | 0.107 / 0.26 m | 420 s | 102 m | %92-97 | 0 |
  | `kendi` | 4/4 | 12/12 | 0.085 / 0.19 m | 741 s | 155 m | %98-99 | 0 |

  Beklentilerin 1, 2, 3 ve 5'i tuttu. 4 de tuttu, ama kıl payı: 14 ve 16'da keşif 762 ve 750 s sürdü (sınır 900 s), tur 940 ve 927 s.
- **D-32 ve D-33 birlikte:** `kendi` 36/36, `hazir` 35/36 kazazede. Bir kişilik fark, kendi programımızın daha iyi bulduğunu göstermeye yetmez; ama
  süresi yaklaşık 1.7 kat. Karar kuralının dokunma şartı tutmadı: **K-032 "Önerildi" kalıyor.**

## D-34: Uzaktaki ufak köşelere geri gitmeyen program; L tünel

- **Değişiklik:** Bir hedef, yolun her metresi için 0.1 m2 daha fazla yeni zemin göstermeli; bir hedefe verilen süre 60 s + 6 s/m. Simülasyonsuz testte
  (`test_view_planner.py`) mağarada yol 116 m'den 95 m'ye indi, kameranın gördüğü zemin %97'den %96'ya.
- **Yöntem:** Üç ayar, yerleşim 82-87 (hiç kullanılmadı), 18 tur:
  - `hazir`: D-32 ile aynı
  - `kisa`: yukarıdaki değişiklik
  - `yakin`: `kisa` + yolun ağırlığı iki katı (`distance_weight` 0.3 m^-1): önce yakınını bitirir
- **Beklenti (2026-12-14, deneyden önce):** (1) Hepsi 6/6 eve döner. (2) `kisa` ve `yakin` en az 17/18 kazazede. (3) İkisi de `hazir`ın süresinin en fazla
  1.4 katı. (4) Kamera her turda en az %90 görür. (5) `yakin` `kisa`dan daha az yol yapar. Kişiye dokunma düzeltilmedi, yine olabilir.

- **Sonuç** (boş işlemci ortalama %64, en az %24):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Kamera | Dokunma | 5 cm'den çok yaklaşma |
  |---|---|---|---|---|---|---|---|
  | `hazir` | 6/6 | 17/18 | 0.073 / 0.16 m | 174 s | %86-92 | 0 | 0 |
  | `kisa` | 6/6 | 16/18 | 0.048 / 0.10 m | 369 s | %54-99 | 0 | 1 |
  | `yakin` | 6/6 | 16/18 | 0.063 / 0.14 m | 281 s | %96-99 | 0 | 1 |

  | # | Beklenti | Tuttu mu? |
  |---|---|---|
  | 1 | Hepsi 6/6 eve döner | Evet (`kisa` 87 süre sınırında döndü) |
  | 2 | `kisa` ve `yakin` en az 17/18 | **Hayır** (16 ve 16) |
  | 3 | Süre `hazir`ın en fazla 1.4 katı | **Hayır** (2.1 ve 1.6 kat) |
  | 4 | Kamera her turda en az %90 | **Hayır:** `kisa` 87 %54 |
  | 5 | `yakin` `kisa`dan daha az yol yapar | Ayırt edilemedi: 82-86'da ortalama 53'e karşı 49 m, yani **hayır** |

- **`kisa` 87: robot 876 s yerinde kaldı** (7 m yol, 1/3 kazazede). Kaya yığınının yanında yüzü duvara dönük sıkıştı. İki yazılım hatası:
  1. Geri çıkma ya 0.4 m gidiyor ya hiç gitmiyordu; arkada 0.5 m'ye yakın boşluk vardı ama pay ile birlikte yetmedi. Artık 0.3, 0.2, 0.1 m de deneniyor.
     Bu kısım iki programda da ortak.
  2. `kendi` programda hedef seçme ve hedefi bırakma kuralları aynı sınırı farklı yuvarlıyordu: aynı hedef 1603 kez bırakılıp yeniden seçildi. Düzeltildi.

## D-35: Aynı üç ayar, sahte mağara

- **Yöntem:** Yerleşim 18-20 (hiç kullanılmadı), 9 tur.
- **Beklenti (2026-12-14, deneyden önce):** (1) Hepsi 3/3 eve döner. (2) `kisa` ve `yakin` en az 8/9 kazazede. (3) İkisi de `hazir`ın süresinin en fazla
  1.4 katı. (4) Kamera her turda en az %90 görür.
- **Karar kuralı (D-34 ve D-35 birlikte):** Süresi `hazir`ın 1.4 katını geçmeyen ve en az onun kadar kazazede bulan ayar seçilir; ikisi de uyarsa daha kısa
  süren. Hiçbiri uymazsa hazır program kullanılır ve K-032 reddedilir. Dokunma ayrı iştir, seçilen programdan bağımsız çözülecek.

- **Sonuç** (boş işlemci ortalama %62, en az %32):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Kamera | Dokunma |
  |---|---|---|---|---|---|---|
  | `hazir` | 3/3 | 8/9 | 0.070 / 0.12 m | 388 s | %91-95 | 0 |
  | `kisa` | 3/3 | 9/9 | 0.104 / 0.21 m | 494 s | %98 | 0 |
  | `yakin` | 3/3 | 9/9 | 0.087 / 0.20 m | 642 s | %98 | 0 |

  Beklenti 1, 2 ve 4 tuttu. 3, `kisa`da tuttu (1.27 kat), `yakin`da tutmadı (1.65 kat).
- **Karar kuralı (D-34 + D-35):** Kazazede üç ayarda da 25/27. Süre `kisa`da 1.67, `yakin`da 1.64 kat: sınır 1.4. **Kurala göre ikisi de geçmedi.** `kisa`nın
  süresini tek bir tur (87, yazılım hatası) bozdu; o tur olmasa 1.4'ün hemen altında kalırdı. Sonucu bu turu atarak değiştirmiyoruz: hata düzeltilip aynı
  kuralla, yeni yerleşimlerde bir kez daha denenir (D-38). `yakin` elendi.

## D-36: Aynı üç ayar ortak sanal makinede; L tünel

- **Soru:** Keşif şimdiye kadar sadece Mac'te çalıştı. `me48b-sim`de (4 çekirdek) de aynı sonucu veriyor mu?
- **Yöntem:** D-34'ün üç ayarı, yerleşim 88-91 (hiç kullanılmadı), 12 tur; kamera yavaşlamasın diye birer birer (K-023). Sürücü: `sirayla.sh`.
- **Beklenti (2026-12-14, deneyden önce):** (1) Hepsi 4/4 eve döner. (2) Her ayar en az 11/12 kazazede. (3) Süre sıralaması Mac'teki gibi: `hazir` en hızlı.
  (4) Simülasyon hızı (RTF) ortalama en az 0.8 (D-13'te keşif ve `move_base` olmadan 0.87). Dokunma yine olabilir.
- **Sonuç** (12 tur, RTF 0.75-0.80):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Kamera | Dokunma |
  |---|---|---|---|---|---|---|
  | `hazir` | 4/4 | 9/12 | 0.118 / 0.30 m | 177 s | %86-92 | 0 |
  | `kisa` | 4/4 | 11/12 | 0.079 / 0.21 m | 277 s | %96-97 | 0 |
  | `yakin` | 4/4 | 11/12 | 0.076 / 0.15 m | 302 s | %97-98 | 0 |

  Beklenti 1 ve 3 tuttu. 2, `hazir`da tutmadı; 4 tutmadı (RTF 0.78). `hazir` 88 tünelin %65'ini görüp "bitti" dedi ve 2 kazazedeyi buldurmadan döndü:
  D-30'daki erken dönüş hâlâ oluyor. Süreler simülasyon zamanıdır.

## D-37: Bacaklara haritada 15 cm pay; L tünel, ortak sanal makine

- **Neden:** D-32 `kendi_76`'da bacağın robota bakan gerçek kenarı ile yerel haritadaki engel karşılaştırıldı: haritadaki kenar ~10 cm geride. Robot
  boş sandığı yerden geçip ayağa çıktı.
- **Değişiklik:** `me48b_low_laser_margin`: yalnız alçak lazerin gördüğü, ana LiDAR'ın üstünden baktığı şeyler (bacaklar) 0.15 m büyütülür
  (`move_base.launch leg_margin:=0.15`). Duvarlar aynı kalır, tünel daralmaz.
- **Yöntem:** `hazirpay` ve `kisapay` (D-34 `hazir` ve `kisa` + pay + iki düzeltme), yerleşim 76, 81, 86, 87 (kendi programımızın bacağa 5 cm'den çok
  yaklaştığı ya da sıkıştığı yerler) ve 92, 93 (yeni); 12 tur, birer birer. Karşılaştırma önceki turlarla yapılır (çoğu Mac'te), ayrı kontrol turu yok.
- **Yanlış başlangıç:** İlk deneme 20:20'de başladı, `hazirpay` 76'dan sonra durduruldu, sonucu kullanılmıyor: Husky'nin `front_laser`'ı baş aşağı takılı
  (TF: 180° roll; Kayra da fark etmişti), program sağla solu karıştırıyordu. Düzeltildi, teste eklendi, deney baştan başladı.
- **Beklenti (2026-12-14, deneyden önce):** (1) 12/12 eve döner. (2) Dokunma 0, 5 cm'den çok yaklaşma 0. (3) En yakın mesafenin ortancası `kisapay`da en
  az 0.20 m (D-34 `kisa`: 0.15). (4) Robot hiçbir turda 60 s'den uzun yerinde kalmaz. (5) En az 33/36 kazazede.

- **Sonuç** (12 tur; son 4'ü 8 çekirdekli makinede iki tur yan yana):

  | Ayar | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Kamera | Dokunma | En yakın mesafe (ortanca) |
  |---|---|---|---|---|---|---|---|
  | `hazirpay` | 6/6 | 18/18 | 0.089 / 0.22 m | 167 s | %69-91 | 0 | 0.21 m |
  | `kisapay` | 6/6 | 16/18 | 0.068 / 0.13 m | 369 s | %51-99 | 1 (92) | 0.15 m |

  Yalnız beklenti 1 ve 5 tuttu (34/36). `kisapay` 92'de bacağa dokundu: pay tek başına yetmiyor. `kisapay` 87 toplam 587 s yerinde durdu: alçak lazer
  haritadan hiç silmediği ve odometri kaydığı için robotun çevresinde eski bacakların kopyaları kaldı. Çözüm: bir dakikada iki geri çıkma
  yetmezse haritalar temizlenir (bu deneyden sonra yazıldı, D-41'de ilk kez deneniyor).
- `hazirpay` bugüne kadarki en iyi `hazir` sonucu, ama yerleşimlerin dördünü önceki zor turlardan seçtik ve yalnız 6 tur: payın etkisi diye okunamaz.

## D-38: Son karşılaştırma, düzeltilmiş program ve hazır program; tünel (D-39: mağara)

- **Yöntem:** `hazir` ve `kisa`, iki düzeltmeyle (pay yok). Yerleşim 94-99 tünel (12 tur), 21-24 mağara (8 tur); hiçbiri kullanılmadı. Mac.
- **Beklenti (2026-12-14, deneyden önce):** (1) 20/20 eve döner. (2) `kisa` en az 28/30 kazazede, `hazir` 26-29. (3) `kisa`nın süresi `hazir`ın 1.4 katını
  geçmez (D-34 + D-35'te bozuk tur dışında 1.4'e çok yakındı, tutmayabilir). (4) Kimse 60 s'den uzun yerinde kalmaz.
- **Karar kuralı (D-34 ile aynı, bu deney son):** `kisa` iki dünyada toplam en az `hazir` kadar kazazede bulur **ve** toplam süresi 1.4 katı geçmezse K-032
  "Geçerli" olur. Yoksa hazır program kullanılır, K-032 reddedilir.

- **Sonuç D-38 (tünel) ve D-39 (mağara):**

  | Ayar | Dünya | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Dokunma |
  |---|---|---|---|---|---|---|
  | `hazir` | tünel | 6/6 | 16/18 | 0.065 / 0.19 m | 244 s | 0 |
  | `kisa` | tünel | 6/6 | 18/18 | 0.085 / 0.16 m | 269 s | 0 |
  | `hazir` | mağara | 4/4 | 10/12 | 0.094 / 0.18 m | 373 s | 1 (22) |
  | `kisa` | mağara | 4/4 | 11/12 | 0.092 / 0.19 m | 686 s | 0 |

  Beklenti 1 ve 2 tuttu. 3 ve 4 tutmadı: `kisa` 24, D-37'deki hatayla 509 s yerinde durdu (haritalar eve dönerken temizlenince hemen yürüdü). `hazir` 99 ve
  24'te zeminin %65 ve %74'ünü görüp "bitti" dedi ve her birinde kazazede eksik kaldı.
- **Kuralın sonucu:** kazazede 29/30'a karşı 26/30 (geçti), toplam süre 4358 s'ye karşı 2956 s, **1.47 kat: sınır 1.4, geçmedi.** Takılan tur atılsaydı
  geçerdi, ama kural tur atmaya izin vermiyor. Kurala göre hazır program kullanılır. Son karar K-032'de.

## D-40: Eğimli zemin; düz tünelde tümsek, 5°, 10°, 15°

- **Soru:** Robot ne kadar eğime çıkabiliyor, ve 2D LiDAR eğimi hangi açıdan sonra duvar sanıyor? (`docs/plan.md` bölüm 5; maden dünyası
  denemesinde eğik ölçümlerin 2/3'ünde yer duvar görünmüştü.)
- **Hesap:** LiDAR yerden 0.44 m'de, yatay bakıyor. α açılı rampa, başladığı yerden 0.44 / tan α sonra ışının yüksekliğine ulaşır: 5°'de 5.0 m,
  10°'de 2.5 m, 15°'de 1.6 m. Tümsek 0.60 m yüksek olduğu için düz zeminden bakınca her üç açıda da rampa ışını keser. Alçak lazer (0.17 m) için
  1.9 / 1.0 / 0.6 m. (Düzlem geometrisi; LiDAR'ın tek düzlemde ölçtüğü: Siegwart §4.1.6, s. 108.)
- **Yöntem:** `make_test_ramp.py` dünyaları: 5 m düz, rampa, 2.5 m tepe, rampa, 9 m düz; genişlik 3 m. Açı başına 3 ayar x yerleşim 1, 2; 18 tur, Mac:
  - `elle`: gerçek konumla sürülür (navigasyon yok): robot çıkabiliyor mu, harita nasıl oluyor?
  - `ust`: hazır keşif programı, yalnız ana LiDAR
  - `alcak`: aynısı + alçak lazer (yerel haritadan engel silmiyor)
- **Beklenti (2026-12-14, deneyden önce):** (1) `elle` üç açıda da tümseği aşar ve döner. (2) Üç açıda da haritada tümsekte yanlış duvar olur. (3) `ust` 5°'yi
  aşar (yaklaştıkça yanlış duvar geri çekilir ve silinir), 15°'yi aşamaz; 10° belirsiz. (4) `alcak` üç açıda da aşamaz, çünkü rampayı engel sayıp
  silmiyor. (5) `elle`de SLAM konum hatası en fazla 0.5 m.
- **Özet script'i:** `rampa_ozet.py`.
- **Sonuç** (18 tur; açı başına her ayardan 2 tur):

  | Ayar | Tümseği aşan (5° / 10° / 15°) | En büyük eğim | En büyük SLAM hatası | En büyük odometri hatası |
  |---|---|---|---|---|
  | `elle` | 2/2, 2/2, 2/2 | 5.0°, 10.1°, 15.5° | 2.8-6.1 m | 0.28-0.47 m |
  | `ust` | 0/2, 0/2, 0/2 | 15.2° | 0.07-6.5 m | 0.14-5.7 m |
  | `alcak` | 0/2, 0/2, 0/2 | 11.8° | 0.09-0.18 m | ölçülmedi |

  - Beklenti 1, 2 ve 4 tuttu. **3 tutmadı:** keşif 5°'yi bile aşamadı; rampa haritada baştan sona duvar, program "keşif bitti" deyip döndü.
    `ust` 2, 10° ve 15°'de tepeye çıktı ama haritası 5-6.5 m kaydığı için girişe dönemedi, kendini girişte sandı.
  - **5 hiç tutmadı.** Rampadan önce SLAM hatası en çok 0.13 m. Rampaya çıkınca lazer yere bakıyor, yer duvar sanılıyor ve harita 3-6 m kayıyor. Aynı
    `elle` turlarında odometri (tekerlek + IMU) 0.5 m içinde kaldı.
  - `ust` 2, 5°'de 5.7 m odometri hatası: robot bir şeye dayanıp tekerlekleri döndürmüş olabilir (kameradan bakılmadı, tahmin).
- **Sonuçları:** Robot eğime çıkabiliyor; sınırı 2D haritalama koyuyor. Final dünyasında rampa yok (K-035). Küçük tümsekler için D-42.

## D-41: Maden dünyasında ilk turlar, ortak sanal makine

- **Soru:** Şimdiye kadar kendi yaptığımız düz duvarlı dünyalarda çalışan sistem, gerçek maden biçimli dünyada da (K-033) çalışıyor mu?
- **Yöntem:** `hazir` ve `kisa` (D-38 ayarları, keşif süresi en çok 1500 s), yerleşim 1-4, 5 kazazede, 8 tur; 8 çekirdekli sanal makinede iki tur yan yana.
  Bu dünyada daha önce hiç tur atılmadı. Yeni: iki kez geri çıkıp kurtulamazsa haritaları temizleme (D-37 sırasında yazıldı, simülasyonda ilk kez),
  görev sonunda otomatik rapor (`report/report.md` ve harita).
- **Beklenti (2026-12-14, deneyden önce):** (1) 8/8 eve döner. (2) `kisa` en az 18/20, `hazir` en az 15/20 kazazede. (3) Ortalama konum hatası en fazla
  0.30 m (daha uzun yol, halka). (4) Süre `hazir` ~600 s, `kisa` ~1000 s. (5) Kimse 60 s'den uzun yerinde kalmaz. (6) Zemin inişli çıkışlı
  olduğu için alçak lazer yer yer zemini engel sanabilir; en çok buradan sorun bekliyorum. (7) RTF en az 0.7.

- **Sonuç (`olcumler.csv`, `evaluate_runs`); 11 tur:**

  | Ayar | Yerleşim | Eve döndü | Kazazede | Ortalama / en büyük hata | Süre | Yol | En uzun durma | Dokunma |
  |---|---|---|---|---|---|---|---|---|
  | `hazir` | 1-4, 6, 7 | 6/6 | **30/30** | 0.11 / 0.60 m | 748 s | 205 m | 20 s | 0 |
  | `kisa` | 1-4, 6 | 5/5 | **25/25** | 0.12 / 0.23 m | 1298 s | 292 m | 7 s | 0 |

  Beklenti 1, 2, 3, 5 tuttu; 6'daki sahte engel sorunu çıkmadı (zemin düz). 4'te ikisi de biraz uzun (600 ve 1000 s bekliyordum). `kisa` 7 atılmadı (koruma
  durdurdu). 22:49-22:51 arasında Mac'te yanlarında ağır bir hesap çalıştı; 6 ve 7'nin hız ölçüleri kullanılmaz.
- **İki program da herkesi buldu; fark robotun geçtiği yolda.** Aynı turların gerçek yolundan, 300 rastgele oturma yerinin kaçında etiketin kameraya hiç
  girmeyeceği (`gorulen_yer_mesafeler.py`):

  | Etiket kaç metreden okunur sayılıyor? | `hazir` | `kisa` |
  |---|---|---|
  | 7 m (D-04'te her açıda okundu) | %10.6 (tur tur %8-15) | %0.2 |
  | 10 m (en uzak okuma) | %6.1 (%5-8) | %0.0 |

  Yani `hazir` ile 100 kazazedede yaklaşık 6-11 kişi kaçar; 30/30 görme ihtimali zaten yaklaşık %4-15'ti. Bu bir hesap, ölçüm değil: kazazedelerin yolu
  değiştirmesini ve etiketin kısmen kapanmasını saymaz.

## D-42: Madenin zemini yer yer bozuk; robot eğikken lazeri yok saymak işe yarıyor mu?

- **Neden:** Proje önerimizde zemin "çoğunlukla düz, yer yer bozuk". `mine_dark` zemini ölçülünce düz çıktı (524 m²'nin %0.3'ü 5 cm'den yüksek).
  `mine_uneven_dark.world`: aynı maden, dört geçitte 4.8 m çaplı, en çok 5 cm yüksek tümsekler (robot bir kolun dördünden de geçmek zorunda kalabilir).
- **Değişiklik:** `level_scans`: IMU'ya göre robot 1.5°'den çok eğikken iki lazerin ölçümü de SLAM'e ve costmap'lere verilmez (D-40'ta haritayı bozan buydu).
- **Yöntem:** `son` (D-44'ün ayarları) ve `sonduz` (+ `level_only`), yerleşim 8, 9; 4 tur, ortak sanal makine, ikisi yan yana. (İlk planda keşfi hazır
  program yapacaktı; K-032 kararından sonra, hiç tur atılmadan değişti. Aşağıdaki `hazir` = `son`, `hazirduz` = `sonduz` diye okunur, 10 kazazede.)
- **Beklenti (2026-12-14, deneyden önce):** (1) En büyük eğim 3-8°. (2) `hazirduz` 3/3 eve döner, en az 12/15 kazazede. (3) `hazir`da yerde sahte engeller
  olur; en az bir turda robot takılır ya da keşif erken biter. (4) `hazirduz`un SLAM hatası `hazir`dan küçük. (5) 0.17 m'deki lazer için risk:
  `hazirduz`da tümseğin üstünde 1-2 s kör gitmek bacağa dokunmaya yol açabilir.

## D-43: Tam görev, tek komut

- **Yöntem:** `roslaunch me48b_mission mission.launch seed:=5` (kendi keşif programımız, maden, 5 kazazede), Mac. Başka hiçbir komut verilmedi.
  İlk deneme olduğu için önceden yazılmış bir beklenti yok.
- **Sonuç:** Girişe döndü, **5/5 kazazede**, ortalama hata 0.10 m (en büyük 0.23), 1315 s, 294 m, kamera zeminin %96'sını gördü. Harita ve rapor:
  `D-43_tam_gorev/`. Aynı yere tekrar tekrar gitmesi yüzünden yol uzun.

## D-44: Son kod: lazer gürültüsü 12 mm, görevin robot modeli, duvar kontrolü

- **Yöntem:** Görevin ayarları (`me48b_husky`, 12 mm, `planners.yaml`, kendi keşif programımız) + duvar kontrolü (K-032), keşif süresi en çok 2400 s
  (1500'dü; `kisa` keşfi zaten ~1250 s sürüyor). Yerleşim 11-18 (kullanılmadı),
  8 tur, 40 kazazede; Mac ve ortak makine yarı yarıya. (İlk planda `hazir` de vardı; K-032 kararından sonra, hiç tur atılmadan çıkarıldı.)
- **Beklenti (2026-12-14, deneyden önce):** (1) 8/8 eve döner. (2) 40/40 kazazede. (3) Ortalama konum hatası en çok 0.16 m (D-41'de 0.11). (4) SLAM hatası en
  çok 0.5 m. (5) 60 s'den uzun duran yok. (6) Duvar kontrolü turu en çok 300 s uzatır. (7) `gorulen_yer.py`de kaçan yer %1'in altında.
- **Sonuç (`D-44_son_kod/`; 11-14 Mac, 15-18 ortak makine):** 8/8 eve döndü, 40/40 kazazede, yanlış yok, ortalama hata 0.085 m (en kötü 0.25 m),
  zemin %100 görüldü, ortalama süre 2168 s, yol 497 m, en uzun durma 9 s, SLAM hatası en çok 0.43 m. Tur 14'te robot bir kazazedeye değdi
  (en yakın mesafe 0.00 m). Beklenti (1)-(5) tuttu. (6) ayrı ölçülmedi: duvar kontrolsüz eşlenik tur yok; turlar D-41'den ~900 s uzun ama keşif süresi
  sınırı da 1500'den 2400 s'ye çıktı. (7) zemin %100 (değerlendirme betiğinin ölçüsü). Bu ayarlar final sınavına (D-45) gitti.

## D-45: Final sınavı (K-037)

- **Yöntem:** D-44'ün ayarları, kod dondurulmuş, yerleşim 101-120 (hiç kullanılmadı), 20 tur, 100 kazazede, müdahale yok. hepsi ortak makinede, ikişer
  ikişer. Başlayan her tur sayılır. D-44'ün bulut turlarının hepsi temizse (eve dönüş, 5/5) kendiliğinden başlar.
- **Geçme şartları (2026-12-15, deneyden önce; K-037):** en az 19/20 eve dönüş, 100/100 kazazede, ortalama hata en çok 0.30 m, en çok 1 turda dokunma, her turda
  harita ve rapor.
- **Beklenti:** (1) 20/20 eve döner. (2) 98-100 kazazede; 100/100 olmasına yarı yarıya ihtimal veriyorum. (3) Ortalama hata 0.10-0.15 m. (4) Süre ~1900 s.
- **Sonuç (`olcumler.csv`, `evaluate_runs`; 2026-12-15 02:51-11:05): GEÇEMEDİ.**

  | Şart | Sonuç | Tuttu mu? |
  |---|---|---|
  | En az 19/20 eve dönüş | 19/20 | Evet |
  | 100/100 kazazede | **99/100** | **Hayır** (tur 105) |
  | Ortalama hata en çok 0.30 m | 0.10 m (en büyük 0.35 m) | Evet |
  | En çok 1 turda dokunma | 0 tur | Evet |
  | Her turda harita ve rapor | 20/20 | Evet |

  Beklentiler: (1) 20/20 tutmadı (19); (2) tuttu (99, aralıkta); (3) tuttu (0.10); (4) ortalama 2019 s, beklenenden biraz uzun.
  Ortalama yol 446 m, SLAM hatası en çok 0.59 m, tur 105 dışında en uzun durma 8 s. Tur 105'in nedeni ve düzeltmesi: D-47.

## D-47: Duvara gömülme düzeltmesi (D-45, tur 105)

- **Ne oldu (D-45, tur 105):** Robot 665. saniyede bir duvarın yanında takıldı; iki kez geri çıkamayınca haritaları temizledi ve hemen geri gitti.
  Arkasını gören bir sensör yok; temizlenen yerel haritada arkası boş görünüyordu, 1 m geri gidip duvara girdi (SLAM haritasında robotun durduğu yer
  duvar). Sonra `move_base` hiçbir hedefe yol bulamadı ("Failed to get a plan"); bu mesaj geri çıkma kontrolünü tetiklemiyordu. 1732 s orada kaldı,
  5 kazazededen 4'ü, eve dönmedi.
- **Düzeltme (`mission_manager`, `back_up.py`):** (1) Geri gitmeden önce SLAM haritasına da bakılır; haritadaki duvarlar temizlenmez. (2) Arkada yer
  yoksa ve önü boşsa 0.1-0.4 m ileri gider. (3) 10 s içinde 4 kez "Failed to get a plan" gelir ve robot bir şeye çok yakınsa, bu da takılma sayılır
  (yalnız yakınken: ulaşılamayan hedef de aynı mesajı veriyor).
- **Yöntem:** Önce Mac'te yerleşim 105 (aynı yerleşim, olay tekrar olmayabilir) ve 19; sonra yeni final sınavı (D-48).
- **Beklenti (2026-12-15, deneyden önce):** İki tur da eve döner, 10/10 kazazede, 60 s'den uzun duran yok.
- **Sonuç (Mac, `D-47_gomulme/`):**

  | Tur | Eve döndü | Bulunan | Ort. hata | En kötü | Süre | En uzun durma | SLAM hatası |
  |---|---|---|---|---|---|---|---|
  | 105 | evet | 5/5 | 0.11 m | 0.22 m | 2215 s | 2 s | 0.40 m |
  | 19 | evet | 5/5 | 0.10 m | 0.19 m | 2430 s | 3 s | 0.33 m |

  Beklenti tuttu: iki tur eve döndü, 10/10, en uzun durma 3 s. Tur 105'teki olay bu sefer çıkmadı (aynı yerleşimde robot başka yoldan gitti),
  yani düzeltmenin o anı kurtardığını bu koşu tek başına göstermiyor; yalnız düzeltmenin bir şeyi bozmadığını gösteriyor. Asıl sınav D-48.
  Sayılmayan başlangıçlar `D-47_iptal/`: ilk iki başlangıç yarıda durduruldu (biri kazazede dosyası yazılmadan, biri ROS kapanınca),
  üçüncüsü klasör zaten var diye hiç başlamadı; sonuçlar yeniden başlatılan turlardan.
- **Düzeltme (2026-12-20):** "Duvara girdi" robotun kendi haritasına göre doğru. Gerçek yoldan (`duvar_temasi.py`) robot gerçek duvara 6.7 cm kala
  durdu ve orada bekledi; iki kısa temas (D-52) görevin son 20 saniyesinde, yeniden geri çıkmaya çalışırken oldu.

## D-48: Final sınavı, ikinci deneme (K-037)

- **Neden:** D-45'te tur 105 eve dönmedi ve bir kazazede bulunmadı; K-037'nin "100/100" şartı tutmadı. Sebep düzeltildi (D-47).
- **Yöntem:** D-45 ile aynı ayarlar, tek fark D-47 düzeltmesi (commit `5b885fa`); yerleşim 121-140 (hiç kullanılmadı), 20 tur, 100 kazazede, ortak
  makinede ikişer ikişer, müdahale yok. Başlayan her tur sayılır. D-47'nin Mac turu temizse kendiliğinden başlar.
- **Geçme şartları (K-037, değişmedi):** en az 19/20 eve dönüş, 100/100 kazazede, ortalama hata en çok 0.30 m, en çok 1 turda dokunma, her turda
  harita ve rapor.
- **Beklenti (2026-12-15, deneyden önce):** (1) 20/20 eve döner. (2) 99-100 kazazede; 100/100 olmasına %60 ihtimal veriyorum (D-44 ve D-45'in 27 temiz
  turunda 135/135, ama 105 gibi bir olay her 20-30 turda bir çıkabilir). (3) Ortalama hata 0.09-0.12 m. (4) Süre ~2000 s.
- **Sonuç (2026-12-15, `D-48_final_sinavi_2/`): GEÇTİ.**

  | Şart (K-037) | Gereken | Sonuç |
  |---|---|---|
  | Girişte biten tur | en az 19/20 | **20/20** |
  | Bulunan kazazede | 100/100 | **100/100**, yanlış 0 |
  | Ortalama yatay hata | en çok 0.30 m | **0.106 m** (en kötü 0.30 m) |
  | Kişiye dokunan tur | en çok 1 | **0** (`evaluate_runs`); ama tur 136'da robot bir kişiye 1 mm yaklaştı, dokunma sayılsa da şart tutar |
  | Harita ve rapor | her turda | 20/20 |

  Ortalama süre 1997 s, yol 457 m, en uzun durma 8 s, SLAM hatası en çok 0.56 m, zemin %99-100 görüldü. Beklenti 1-4 tuttu (ortalama hata 0.106 m,
  süre 1997 s). Tur 127, 128 ve 136'da robot bir kişiye 2 cm'den yakın geçti; dokunma sınırında.

## D-46: Rampa, üç yükseklikte lazerle

- **Soru:** D-40'ta geçilemeyen 5°, 10° ve 15° tümsekler, rampa duvardan ayırt edilince geçilebiliyor mu?
- **Değişiklik (K-038):** `more_lasers` (önde 0.30 m'ye bir lazer, arkada 0.17 / 0.30 / 0.44 m) ve `slope_filter`: aynı yöne bakan üç ölçümün uzaklığı
  yükseklikle düzgün artıyorsa (en çok 20° eğim, en az 0.8 m geniş) o noktalar SLAM'e ve costmap'lere verilmez. Duvarda üç uzaklık eşit; bacakta,
  kutuda biri uymuyor (`slope.py`, birim testleri `test_slope.py`).
- **Yöntem:** D-40 dünyaları, yerleşim 1, 2, kendi keşif programımız, görevin robot modeli, süre sınırı 900 s; 6 tur, Mac (`D-46_rampa/05`, `10`, `15`).
  Özet: `rampa_ozet.py`.
- **Beklenti (2026-12-15, deneyden önce):** (1) 5° ve 10°: 4/4 tur tümseği aşar ve geri döner. (2) 15°: en az 1/2; rampanın başladığı yerde önü kalkarken
  ölçümler üç lazerde aynı anda değişiyor, en çok buradan sorun bekliyorum. (3) SLAM hatası en çok 0.5 m (D-40'ta 6.5 m'ye kadar).
  (4) Bütün kazazedeler bulunur (düz kısımlardalar).
- **İlk deneme (`deneme1/`, 10°, yerleşim 1):** robot rampaya hiç çıkmadı; haritada 7.4 m'de yine duvar vardı. Kaydedilen 446 ölçümün 32'sinde süzgeç 1-28
  noktayı kaçırmış: robot yan dönükken görüş sınırında rampanın dar bir şeridi görünüyor, "en az 0.8 m geniş" şartı da onu duvar sayıyor. Oradan hiç ışın
  geçmediği için haritada tek ölçüm duvar çizmeye yetiyor. Düzeltme: genişlik şartı yalnız engel haritası için (insan bacağı) kaldı, SLAM'e giden
  ölçümde aranmıyor. Aynı kayıtta yeni kodla kaçak: 0 / 446. Turlar bu kodla baştan başlatıldı.
- **Kayıt (`kayit15`, `kayit10`: robot gerçek konumla tümsekten geçip döner, bütün lazerler kaydedilir, sonra süzgeç bilgisayarda tekrar çalıştırılır):**
  15°'de 1367 ölçümün 56'sında kaçak vardı. Hepsi inişte: (1) ana lazer 0.15 m önünde bir şey görüyor (robotun kendisi olmalı); haritada robotun durduğu
  yer duvar oluyor; (2) inişin sonunda alçak ve orta lazer dik bir yüzey, ana lazer ise ondan yakın bir şey görüyor; sebebini bulamadım. Düzeltme:
  0.3 m'den yakın ölçüm ve burun 3°'den çok aşağıdayken ana lazerin tamamı haritaya verilmez; uzaklık sınırı 9.5 → 8 m. Sonra kaçak: 15°'de 3 / 1367,
  10°'de 13 / 1395 (yan duvarın dibinde 0.2 m'lik parçalar).
- **Üçüncü deneme (`deneme3/`):** 10° keşif turunda yine 7.6 m'de duvar; robot aşamadı. 15° turu kaydedildi (`kapk15`): robot rampanın önünde dönerken
  rampa yanına geliyor; orada ön ve arka tampon lazeri görmüyor (ikisi de ±86°), süzgeç 3 m'ye kadar olan yan ölçümleri geçiriyordu. Düzeltme: bir kez
  rampa olduğu doğrulanan yer `odom` çerçevesinde hatırlanır (`Memory`, 0.15 m'lik hücreler, 300 s), sonra oraya düşen her ölçüm haritaya verilmez.
  Üç kayıtta da kaçak: 0. Keşif turları bu kodla.

- **Kuyruktaki turlar (eski kod, 3cf878b):** 5°: 2 tur, ikisi de tümseği aştı ama eve dönmedi (SLAM 1.3 ve 2.6 m kaydı; birinde 538 s durdu).
  10°: 1 tur aştı, dönmedi (SLAM 2.2 m). 15°: 2 tur, tümseğe çıkamadı (yol 8-11 m), biri eve döndü.
- **538 s durmanın nedeni (5°, tur 1):** Robot rampadan inerken burnu eğik; ön lazerler düz zemini de rampa sanıyor, o ışınlar haritaya "boş"
  yazılınca tünelin sonundaki duvar silindi, keşif programı duvarın arkasına (x 32-35 m, tünel 30.2 m'de bitiyor) hedef seçip ulaşamadı.
  **Düzeltme (b18349e):** robot 3°'den fazla eğikken "boş" yazılmaz, yalnız yok sayılır.
- **Düzeltmeden sonra 5° (`05b/`):** sahte boşluk gitti, ama SLAM yine 4 m kaydı. Kayma yana değil, tünel boyunca: 230. saniyede robot duruyorken
  harita konumu 2.3 m geri atladı. 3 m genişliğinde düz duvarlı tünelde her yer lazere aynı görünüyor; boyuna konumu yalnız uçlardaki duvarlar
  ve rampanın kendisi belli ediyordu, rampayı artık yok saydığımız için o da gitti. D-40'ta `elle` turlarında da 2.8-6.1 m kayma vardı.
- **Soru:** Kayma rampadan mı, yoksa tünelin pürüzsüz olmasından mı? **Yöntem:** Aynı dünyalar, duvarlardan 0.25-0.35 m çıkıntılı 16 blok
  (`test_rampN_rocky`, `make_test_ramp.py`); gerçek maden duvarı da düz değil. 5° ve 10°, yerleşim 1, düzeltilmiş kod.
- **Beklenti (2026-12-15, deneyden önce):** (1) SLAM hatası en çok 0.5 m. (2) 5°'de robot tümseği aşar ve eve döner; 10°'de de aşar, dönüş
  belirsiz (tümseğin tepesinde eğik giderken kayma olabilir). (3) Haritada rampada yanlış duvar yok. Tutarsa rampanın asıl sorunu düz tünelde
  boyuna konum belirsizliği, robot değil.

- **Sonuç (taşlı duvar, `05r/`, `10r/`; kod b18349e):** 5°: tümseği aştı, 155 m yol, ama eve dönmedi (900 s süre doldu); SLAM hatası en çok
  1.0 m (pürüzsüz tünelde 4.0 m). 10°: 39 m, 391 s durdu, eve dönmedi, SLAM 0.69 m. Beklenti (1) tutmadı (0.5 m), (2) tutmadı, (3) tuttu
  (yanlış duvar yok). Çıkıntılar kaymayı dörtte birine indirdi, yani pürüzsüz tünel sebebin bir parçası; ama tek başına yetmedi.
- **Bu deneyin sonu (2026-12-15):** Rampayı ayırmak (sahte duvar yok) çalışıyor; tümsekten sonra konum hâlâ 0.7-1 m kayıyor ve robot süresinde
  dönemiyor. 2D haritayla rampanın sınırına geldik; sıradaki adım 3D LiDAR olurdu. Sınav koduna (D-48) alınmadı, final dünyasında rampa yok (K-035).
  Raporun "Sloped Floor" bölümünde yazılı.

## D-49: Geri sürüş, arka lazerle

- **Neden:** D-22'de geri sürüşe izin verince 10 turdan 7'si bitti (izin yokken 9). Sebep geri gitmenin kendisi değildi: robot arkasını görmeden
  duvara geri girdi, tekerlekler döndü, odometri 2 s'de 0.39 m yürüdü sandı, SLAM 6 m kaydı. Şimdi arkada alçak lazer var (`more_lasers`),
  yerel haritaya arkadaki engeller de giriyor; DWA'ya en çok 0.2 m/s geri izni verildi (`reverse:=true`).
- **Yöntem:** D-44 ile aynı ayarlar + `more_lasers:=true reverse:=true`; yerleşim 11-14 (D-44 Mac turlarıyla eşlenik), Mac'te tek tek.
- **Beklenti (2026-12-15, deneyden önce):** (1) 4/4 eve döner, 20/20 kazazede. (2) Ortalama hata en çok 0.12 m (D-44'te bu turlar 0.08).
  (3) Hiçbir turda robot arkasındaki duvara çarpıp takılmaz (en uzun durma 60 s'den kısa, SLAM hatası en çok 0.5 m). (4) Tur süresi D-44'teki
  eşinden ortalamada en çok %10 farklı; geri sürüş dar yerde dönüşü kısaltır ama DWA geri yolları da dener, kazanç küçük olur. Kazanç yoksa
  sınav ayarına alınmaz (sınav tekrarı gerekir).
- **Sonuç (`D-49_geri_surus/`, Mac, tek tek):**

  | Yerleşim | Eve döndü | Bulunan | Ort. hata | Süre | D-44'teki eşi | Fark | SLAM hatası |
  |---|---|---|---|---|---|---|---|
  | 11 | evet | 5/5 | 0.07 m | 2432 s | 2243 s | +8 % | 0.25 m |
  | 12 | evet | 5/5 | 0.06 m | 2541 s | 1866 s | +36 % | 0.26 m |
  | 13 | evet | 5/5 | 0.08 m | 2501 s | 2500 s | 0 % | 0.36 m |
  | 14 | evet | 5/5 | 0.10 m | 2519 s | 2250 s | +12 % | 0.33 m |

  Beklenti (1)-(3) tuttu: 4/4 eve döndü, 20/20, ortalama hata 0.077 m, en uzun durma 13 s, SLAM en çok 0.36 m; arkadaki duvara giren olmadı.
  **(4) tutmadı:** turlar ortalamada %13 uzun (2498 s / 2215 s). Tur 14'te robot bir kişiye değdi (0.00 m; D-44'te aynı yerleşimde de değmişti).
  Kazanç yok, sınav ayarına alınmadı.


## D-50: Ek ölçütler, sonradan, D-48 kayıtlarından (simülasyon yok)

- **Neden:** Benzer çalışmalar haritanın doğruluğunu (RoboCup Rescue Virtual, Balaguer vd. 2009, doi.org/10.1007/s10514-009-9141-z;
  github.com/RuthiKode/autonomous_rescue_robot), bütün yol boyunca konum hatasını (ATE, Sturm vd. 2012, doi.org/10.1109/IROS.2012.6385773) ve
  alanın ne kadar çabuk tarandığını da raporluyor. D-48'de bunlar yoktu.
- **Yöntem:** `ek_olcutler.py mine docs/experiments/D-48_final_sinavi_2`. Her turun kayıtlı `map.npz`, `track.csv`, `detection.log` ve
  `exploration.log` dosyalarından; gerçek değerler madenin zemin resminden ve Gazebo'dan (robot bunları kullanmadı). Tanımlar script'in başında.
  Haritayı 0.5 m kaydırınca IoU %95.6'dan %85.7'ye, yanlış duvar %2'den %20'ye çıktı (ölçünün çalıştığının kontrolü). Beklenti yazılmadı:
  sonradan yapılan bir ölçüm, sonuç değişmez.
- **Sonuç (20 tur, ortalama ± SS; `D-48_final_sinavi_2/ek_olcutler.csv`):**

  | Ölçü | Ortalama ± SS | Aralık |
  |---|---|---|
  | Boş alan IoU (gerçek zemine göre) | %95.7 ± 1.0 | 92.8-96.9 |
  | Aynısı, 0.2 m toleransla | %99.8 ± 0.2 | 98.9-99.97 |
  | Kayada "boş" denen hücre | %0.17 ± 0.18 | 0.03-0.86 |
  | Duvar hücrelerinin %95'inin kayaya uzaklığı | 0.09 ± 0.04 m | 0.05-0.20 |
  | Yol boyunca konum hatası (ATE RMSE), SLAM | 0.13 ± 0.04 m | 0.07-0.22 |
  | Aynısı, yalnız odometri (EKF) | 0.99 ± 0.38 m | 0.27-1.64 |
  | Kameranın zeminin %50'sine bakması | 332 ± 54 s | 280-510 |
  | Kameranın zeminin %90'ına bakması | 830 ± 140 s | 619-1079 |
  | İlk kazazede (görev başından; girişten görülen 0 s) | 38 ± 51 s | 0-156 |
  | Son kazazede | 486 ± 163 s | 286-1007 |

  Kamera tekrarında zeminin %99.7'si görülüyor (robotun kendi raporu %97 diyor: o, kendi haritasına göre sayıyor). Rapora "Map, Path and
  Coverage" bölümü ve tablosu olarak eklendi.

## D-51: Duvar teması ölçüsünün doğruluğu, Gazebo'nun temas kaydıyla

- **Neden:** `duvar_temasi.py` (K-040) duvar temasını gerçek yoldan ve çarpışma mesh'inden hesaplıyor; doğru mu? D-45 tur 105 bilinen bir temas
  sanılmıştı, ama robot orada duvardan 6.7 cm uzakta, komut almadan duruyordu ("duvara girdi" SLAM haritasındaki duvardı), kullanılamadı.
- **Yöntem:** Görevin robotu (`me48b_husky`, 1.2, alçak lazer), `mine_dark`, navigasyon yok. Robot girişten (0, 0) beş kez bilerek duvara sürüldü
  (0.2 m/s; ileri 0°, geri 0°, ileri 90°, ileri 45°, geri 90°; `contact_test.py`), her seferinde `/gazebo/set_model_state` ile başa alındı. Gerçek
  konum 20 Hz; Gazebo'nun temasları `gz topic -e /gazebo/mine_dark/physics/contacts` (20 Hz). Husky ile maden arasındaki temaslardan normali dikey
  olmayanlar (|n_z| < 0.5) "yan temas" sayıldı (tekerleğin zemine basması değil; `parse_contacts.py`). Ortak makine, tek simülasyon. Beklenti yazılmadı.
- **Sonuç (`D-51_temas_testi/`):**
  - Olay düzeyinde: 5 temasın 5'i bulundu, her biri tek olay; başlangıç Gazebo'nunkinden en çok 0.29 s önce/sonra (0.04-0.29 s). Yaklaşırken
    yanlış temas yok.
  - Gazebo'nun temas anlarında ölçünün açıklığı: ortanca 0.001 m, %95 0.002 m, en çok 0.012 m. Bu yüzden eşik 2 cm. Temas olmayan anlarda en küçük
    açıklık -0.005 m.
  - Örnek düzeyinde (2 cm eşik): temas anlarının %100'ü bulundu; "temas" denen anların %78'inde Gazebo da temas bildirdi. Fazlası, sürüş bitince
    duvara 1 cm'den yakın duran robot: ölçü olay sayısını doğru, süreyi fazla veriyor.
  - Bu sırada fark edildi: sanal makine artık e2-standard-8 (8 çekirdek).

## D-52: Duvar ve kaya teması, D-45 ve D-48 (sonradan, simülasyon yok)

- **Yöntem:** `duvar_temasi.py --check` iki final denemesinin 40 turunda (`D-45_final_sinavi/duvar_temasi.csv`, `D-48_final_sinavi_2/duvar_temasi.csv`).
- **Sonuç:** D-48 (geçen deneme): **20 turun hiçbirinde temas yok**, en küçük açıklık 0.059 m; kutular 2 cm büyütülünce de 0. D-45: 2 turda 3 kısa
  temas (tur 105: 2 olay, toplam 4.1 s; tur 119: 1 olay, 0.3 s); kutular 2 cm küçültülünce 0, büyütülünce 2. "Komut var ama robot kımıldamıyor"
  anı iki denemede de bulunmadı. Rapordaki KPI tablosuna "0 (closest 0.06 m)" olarak girdi.

