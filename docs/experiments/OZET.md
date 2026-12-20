# Deneylerin özeti: D-01'den D-52'ye

Her deney tek cümleyle: amaç ne, ne yapıldı ya da değişti, sonuç ne oldu.
Kaynak: [`README.md`](README.md) (bu klasörde) (her deneyin tam kaydı, beklentileri ve dosyaları orada).
Toplam 52 deney (D-38 ve D-39 aynı başlıkta); kayıtlı yaklaşık 380 simülasyon turu.

## 1. Kazazedeyi görmek (D-01 – D-08)

- **D-01 Hesaplanmış görüntüde etiket okuma:** 20 cm'lik etiketin 5 m'ye yetip yetmediğini görmek için kamera görüntüsü bilgisayarda hesaplandı; etiket 2–10 m arasında her karede okundu, 5 m'de hata 2–5 cm.
- **D-02 Aydınlık tünelde okuma:** Gazebo'da kaç metreden okunduğunu ölçmek için güneşli tünelde robot ışığı olmadan denendi; güneş arkadan geldiği için etiketin yüzü gölgede kaldı, sadece 3 m'ye kadar okundu, 5 m hedefi tutmadı.
- **D-03 Sahte kamerayla tanıma ve konum programı:** `apriltag_ros` ile kendi konum programımızın birlikte çalıştığını görmek için hareket eden sahte bir kamera kullanıldı; konum hatası 2 mm.
- **D-04 Karanlık tünelde robot ışığıyla:** Yalnız robotun ışığıyla 5 m'den okunup okunmadığı denendi; 2–7 m arasında her açıdan okundu, 5 m hedefi tuttu (hata 1–7 cm).
- **D-05 Sürerken kazazede konumu:** Robot hareket ederken EKF odometrisiyle kazazedenin doğru yerde ve bir kez bulunduğu kontrol edildi; hata 4–9 cm, bir kez sayıldı.
- **D-06 Deney script'inin ilk denemesi:** Otomatik deney script'inin baştan sona çalışıp her kaydı yazdığı Mac'te denendi; çalıştı, beklenti tuttu.
- **D-07 Ortak sanal makinede karanlık deney:** Mac'teki sonuçların makinede de geçerli olduğu denendi; okuma ve konum doğru, duvar arkasındaki kazazede için yanlış alarm yok, ama simülasyon hızı 0.55'e düştü.
- **D-08 Işık simülasyonu yavaşlatıyor mu:** D-07'deki yavaşlığın sebebini bulmak için ışık açık ve kapalı karşılaştırıldı; fark çok küçük, sebep makinenin doluluğuydu, ışık kaldı.

## 2. Kazazedeyi bulmak ve konum hatası (D-09 – D-16)

- **D-09 Üç kazazedeyle tünel turu:** Robotun üç kazazedeyi bulup her birini bir kez sayması denendi; 9'dan 6'sı bulundu, çünkü kamera yalnız öne baktığı için üçü hiç görüş alanına girmedi; iki kez sayılan olmadı.
- **D-10 Gidiş-dönüş:** Kaçan üçünün dönüş yolunda bulunup bulunmadığı denendi; 9/9 bulundu, ama yol uzadıkça konum hatası 1.1 m'ye çıktı ve bir kazazedenin iyi konumu dönüşte bozuldu.
- **D-11 Düzeltilmiş konum kodu:** İyi bir konumun dönüşte bozulmaması için kazazede takip kuralı değiştirildi; iyi konumlar korundu (en çok 4 cm değişti), ama hatalar hâlâ 1 m'ye yakındı ve bir tur köşede takıldı.
- **D-12 Tünelin ortasından rota:** Robot duvara değmeden sürülünce odometrinin ne kadar kaydığı ölçüldü; değmeden de hata 0.7–1.2 m çıktı, yani sorun duvara sürtünmek değildi.
- **D-13 Konumlar SLAM haritasında:** Kazazede konumu odometri yerine gmapping haritasına göre hesaplandı; ortalama hata 0.95 m'den 0.40 m'ye indi, ama 0.4 m hedefi tam tutmadı.
- **D-14 D-13'ün sanal makinede tekrarı:** Kalan hatanın Mac'ten gelip gelmediği denendi; makinede de aynı çıktı (ortalama 0.31 m), yani sebep Mac değil, sürüş biçimi.
- **D-15 Önce dön, sonra düz git:** Kaymanın ilerlerken dönmekten geldiği tahmini denendi; hata beşte bire indi (ortalama 0.08 m), bedeli tur %40–75 daha uzun.
- **D-16 On yeni yerleşim:** D-15'in sonucunun başka yerleşimlerde de tuttuğu kontrol edildi; tuttu (harita hatası çoğunlukla 0.1 m civarı), ama bir turda robot 19° eğildi.

## 3. Robotun kendi yolunu bulması (D-17 – D-23)

- **D-17 `move_base` ile sürüş:** Robotun haritayı bilmeden hedefe gidip dönmesi denendi; 3 turun 2'si tamamlandı, bir turda kişinin bacaklarının üstünden geçti; alçak engelleri gören bir sensör gerektiği anlaşıldı.
- **D-18 Robot gerçekte hangi hızda dönüyor:** DWA'nın en düşük dönüş hızını seçmek için 54 dönüş ölçüldü; asıl model sürdükten sonra düzensiz dönüyordu (komutun ortalama 0.89'u, sapma 0.38), tekerlek sürtünmesi düzeltilince düzenli oldu.
- **D-19 Mac'te aynı anda kaç simülasyon:** Paralel deney için kapasite ölçüldü; 3 simülasyon yavaşlamadan çalışıyor, o seçildi.
- **D-20 Düzeltilmiş tekerlekle yol bulma:** Takılmaların sebebinin düzensiz dönüş olup olmadığı denendi; iki model de 5/5 tamamladı, yeni modelin odometrisi daha iyi (0.27 m'ye karşı 0.46 m).
- **D-21 Aynı karşılaştırma, on yeni yerleşimde:** Yeni tekerleğin gerçekten fark yaratıp yaratmadığı denendi; yeni 7/10, eski 5/10 tamamladı, kural 9 istediği için model kurala göre önerilmedi, ama asıl sebep başka iki sorundu.
- **D-22 Başka global planlayıcı ve geri gitme:** O iki sorunu çözmek için planlayıcı değiştirildi ve geri gitme denendi; yeni planlayıcı 9/10 tamamladı, geri gitme ise robotu duvara soktuğu için 7/10'da kaldı.
- **D-23 Yeni planlayıcı, on yeni yerleşimde:** Planlayıcı düzeltmesi doğrulandı; 10/10 tamamlandı, "yol yok" hatası hiç çıkmadı, ama bir turda 13° eğilme oldu.

## 4. Robotun tek başına keşfetmesi (D-24 – D-31)

- **D-24 İlk keşif:** Robotun hedef verilmeden tüneli kendisi keşfedip dönmesi `explore_lite` ile denendi; bir tur döndü, bir tur takıldı, kazazedelerin hepsi yine bulundu.
- **D-25 Çabuk vazgeçme ve geri çıkma:** Takılmaları azaltmak için üç ayar karşılaştırıldı; `hizli` ayarı 6/6 döndü ve 18/18 buldu, seçildi.
- **D-26 Düzeltilmiş geri çıkma, yeni yerleşimler:** Ayarın yeni yerleşimlerde de tuttuğu denendi; dönüş iyi, ama robot bazen ikinci kola hiç girmeden "keşif bitti" dedi (14/18).
- **D-27 Kavşaklı sahte mağara:** Keşfin kavşak ve çıkmazlı bir yerde de çalıştığı denendi; `hizli` 4/4 döndü, 12/12 buldu.
- **D-28 Hedefi iptal etmeden geri çıkma:** Erken "bitti" demeyi düzeltmek için geri çıkma değiştirildi; 12/12 döndü, ama hâlâ iki turda zeminin yalnız %60'ı görüldü (29/36).
- **D-29 Aynı ayar, mağarada:** 6/6 döndü, 15/18 buldu; D-28'deki sorun yüzünden ayar ana ayar yapılmadı.
- **D-30 Robotun sığmadığı yerleri kapatma:** Robotun dar yerleri hedef almaması için harita 0.4 m büyütüldü ve kişilere pay artırıldı; dönüş 8/8, ama kazazede 16–17/24'te kaldı.
- **D-31 Aynı iki ayar, mağarada:** İki ayar da 4/4 döndü, 11/12 buldu.

## 5. Kamera için kendi keşif programımız (D-32 – D-39)

- **D-32 Kendi programımız ile `explore_lite` yan yana:** Kameranın göreceği yeni zemine göre hedef seçen kendi programımız denendi; kendi 24/24, hazır 23/24 buldu, ama kendi programımız bir kez bir kişiye dokundu ve daha uzun sürdü.
- **D-33 Aynı karşılaştırma, mağarada:** İkisi de 12/12 buldu; kendi programımız kameraya zeminin daha çoğunu gösterdi ama 741 s'ye karşı 420 s sürdü.
- **D-34 Uzaktaki küçük köşelere gitmemek:** Programı hızlandırmak için uzak hedeflerden daha fazla yeni zemin istendi; yine hazır programın 1.6–2.1 katı sürdü, 1.4 hedefi tutmadı.
- **D-35 Aynı üç ayar, mağarada:** Kendi ayarlarımız 9/9, hazır 8/9 buldu, ama yine daha uzun sürdü.
- **D-36 Aynı üç ayar, ortak sanal makinede:** Sonucun Mac'e özel olmadığı kontrol edildi; makinede de aynı tablo (kendi 11/12, hazır 9/12).
- **D-37 Bacaklara haritada 15 cm pay:** Kişilere dokunmayı önlemek için bacaklar haritada büyütüldü; robot yine bir turda bacağa dokundu, pay tek başına yetmedi.
- **D-38 / D-39 Son karşılaştırma, tünel ve mağara:** Düzeltilmiş kendi programımız hazır programla son kez karşılaştırıldı; kendi 18/18 ve 11/12, hazır 16/18 ve 10/12 buldu, ama 1.47 kat sürdü (1.4 kuralı tutmadı).

## 6. Eğim ve maden dünyası (D-40 – D-44)

- **D-40 Eğimli zemin:** Robotun ne kadar eğime çıkabildiği ve 2D LiDAR'ın eğimi ne zaman duvar sandığı denendi; robot 15°'ye çıkıyor ama harita 5°'de bozuluyor, bu yüzden final dünyasında rampa yok.
- **D-41 Maden dünyasında ilk turlar:** Sistemin gerçek maden biçimli dünyada çalışıp çalışmadığı denendi; iki program da herkesi buldu (30/30 ve 25/25), ama hazır programda kenardaki yerlerin %10.6'sı hiç kameraya girmedi, bizimkinde %0.2.
- **D-42 Bozuk zemin:** Proje önerisindeki "yer yer bozuk zemin" için küçük tümsekli bir maden yapıldı ve eğikken lazeri yok sayan kod yazıldı; dünya hazırlandı ama hiç tur atılmadı.
- **D-43 Tek komutla tam görev:** Bütün sistemin tek komutla baştan sona çalıştığı denendi; robot eve döndü, 5/5 buldu, 1315 s sürdü.
- **D-44 Son kod:** Lazer gürültüsü 12 mm, son robot modeli ve duvar kontrolüyle son ayarlar denendi; 8/8 döndü, 40/40 buldu, ama bir turda robot bir kazazedeye değdi; bu ayarlar final sınavına gitti.

## 7. Final sınavı ve sonrası (D-45 – D-52)

- **D-45 Final sınavı, ilk deneme:** Önceden yazılan şartlarla 20 yeni yerleşimde sınav yapıldı; 19/20 döndü, 99/100 buldu, 105. turda robot takıldığı için geçemedi.
- **D-46 Rampa, üç yükseklikte lazerle:** Eğimi duvardan ayırmak için üç lazer ve süzgeç eklendi; sahte duvarlar kalktı ve 5–10° tümsek aşıldı, ama düz tünelde konum 1–4 m kaydı, final robotuna alınmadı.
- **D-47 Duvara gömülme düzeltmesi:** 105. turdaki takılmayı düzeltmek için geri gitmeden önce SLAM haritasına bakma eklendi; iki deneme turu temiz geçti, ama aynı durum tekrar çıkmadığı için düzeltmenin o anı kurtardığı görülmedi.
- **D-48 Final sınavı, ikinci deneme:** Düzeltmeyle 20 yeni yerleşimde sınav tekrarlandı; 20/20 döndü, 100/100 buldu, ortalama hata 0.11 m, kimseye dokunmadı: geçti.
- **D-49 Geri sürüş, arka lazerle:** Robotun arkayı görerek geri gidebilmesi denendi; 4/4 döndü, 20/20 buldu, ama turlar %13 uzun sürdü ve bir turda bir kişiye değdi, kullanılmadı.
- **D-50 Ek ölçütler (simülasyonsuz):** D-48 kayıtlarından harita doğruluğu, yol hatası ve kapsama süresi hesaplandı; harita gerçek zemine %95.7 uyuyor, yol hatası 0.13 m, kamera zeminin %90'ını 14 dakikada görüyor.
- **D-51 Duvar teması ölçüsünün doğruluğu:** Kendi temas ölçümüzün doğru olup olmadığını görmek için robot bilerek 5 kez duvara sürüldü; Gazebo 5 temas kaydetti, ölçümüz 5'ini de buldu.
- **D-52 Final denemelerinde duvar teması (simülasyonsuz):** Bu ölçüyle iki final denemesi tarandı; ikinci denemede (D-48) hiç temas yok, en yakın 6 cm; ilk denemede (D-45) 2 turda 3 kısa temas.
