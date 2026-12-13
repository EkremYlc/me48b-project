# Deney kayıtları

Yapılan her deney burada kalıcı olarak tutulur: ne denendi, ne bekleniyordu, hangi ayarlarla, ne çıktı. Amaç, raporu
yazarken her sayının nereden geldiğini gösterebilmek ve deneyi aynen tekrarlayabilmek.

## Kurallar

1. Her deneyin bir numarası (D-01, D-02, ...) ve bu klasörde kendi alt klasörü vardır.
2. **Beklentiler deneyden önce yazılır.** Sonradan değiştirilmez; tutmadıysa "Sonuç"ta söylenir.
3. Ham veri (CSV), görüntüler, çıktılar ve kullanılan script'ler alt klasöre konur; geçici klasörde bırakılmaz.
4. Başarısız ya da boş çıkan denemeler de yazılır.
5. Büyük dosyalar (rosbag, video) git'e girmez; Drive'a konur ve bağlantısı yazılır.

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
| D-08 | Robot ışığı simülasyonu yavaşlatıyor mu? | Sanal makine | 2026-12-13 | (bekliyor) |
| D-09 | Üç kazazede, bütün tünel boyunca tur | Mac, Gazebo | 2026-12-13 | (bekliyor) |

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
