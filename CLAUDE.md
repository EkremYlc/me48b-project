# ME48B Dönem Projesi: Maden Arama Robotu

Bu dosya hem takım için hem de Claude için çalışma kurallarını içerir. Kural değişirse burayı güncelleyin.

## Proje

Maden kazası sonrası içeri ilk giren, haritasız ve GPS'siz ortamda keşif yapıp harita çıkaran,
kazazedeleri bulup konumlarını raporlayan ve girişe geri dönen bir yer robotu (simülasyon).
Gerekirse hastane teslimat robotu projesine geçilebilir; paket yapısı buna göre projeden bağımsız tutuldu.

## Teorik bilgi kuralı

Herhangi bir teorik bilgi (algoritma, denklem, parametre anlamı, yöntem seçimi gerekçesi vb.) için **varsayım veya
tahmin yapılmaz**. Sıra şöyledir:

1. Önce ders materyali kontrol edilir: ders notları ve slaytlar, lab dosyaları ve textbook'lar.
   Yusuf'un bilgisayarında bunlar depo klasörünün bir üstündeki kurs klasöründedir (depoda değildir):
   - `../Notes/` (ders slaytları ve kişisel notlar)
   - `../Labs/` (Lab 1–7; KF/EKF için Lab 7)
   - `../Textbooks/` (Siegwart, *Introduction to Autonomous Mobile Robots*; Thrun, Burgard, Fox, *Probabilistic Robotics*)
2. Bu kaynaklar o makinede **görünmüyorsa** (ör. başka bir takım üyesinin bilgisayarı ya da sanal makine),
   kullanıcıya yüklü olup olmadıkları sorulur:
   - Yüklüyse yerleri tespit edilir ve bilgiye oradan bakılır.
   - Yüklü değilse ya Yusuf'a sorulur ya da internetten araştırılır.
3. Kaynaklarda bilgi bulunamazsa da aynı şekilde Yusuf'a sorulur ya da internetten araştırılır.
4. **Teorik bilgi hiçbir zaman kaynaksız bırakılmaz:** her teorik bilginin yanında hangi kaynaktan geldiği belirtilir
   (ders notu, lab, textbook bölümü ya da web adresi).

## Ortam

- Ubuntu 20.04, ROS Noetic, Gazebo 11 (Classic), Python 3.8
  - Python 3.8 olduğu için `match-case` kullanılamaz; `if/elif` kullanın.
- Robot: Clearpath Husky (simülasyon). Tüneller dar çıkarsa Jackal.
- Simülasyon makinesi: Google Cloud sanal makinesi `me48b-sim` (Yalın'ın eğitim kredisi). Bağlanma, ilk kurulum
  ve günlük başlat/durdur komutları `docs/vm.md` dosyasındadır. Kurulum `scripts/setup_vm.sh` ile yapılır; kredi
  biterse aynı script yerel bir Ubuntu 20.04 / WSL2 makinesinde çalıştırılır.
- Makinede GPU yok: Gazebo penceresi (gzclient) işlemcinin yarısını yiyor ve 3 FPS civarında kalıyor. Gazebo
  varsayılan olarak penceresiz çalıştırılır, robot ve harita RViz'de izlenir; pencere sadece gerektiğinde açılır.

## Paketler

| Paket | İçerik |
|---|---|
| `me48b_bringup` | Dünyayı, robotu ve sensörleri başlatan launch dosyaları |
| `me48b_navigation` | SLAM, EKF, navigasyon ve keşif ayarları (YAML); konum değerlendirmesi için ground truth kayıt node'u |
| `me48b_mission` | Bizim node'larımız: görev durum makinesi, kazazede konumlandırma |
| `me48b_worlds` | Gazebo dünyaları ve modelleri (maden, enkaz, kazazedeler) |

Node adları `me48b_` ile başlar; yeni bir bağımlılık eklenince ilgili paketin `package.xml` dosyasına da yazılır
ki `rosdep install` her makinede eksiksiz kursun.

## Google Cloud kredisini koruma kuralları

- İş bitince sanal makineyi **durdurun**: kendi bilgisayarınızda `gcloud compute instances stop ...`, makinenin
  içinden `sudo shutdown -h now` ya da konsolda Stop (bkz. `docs/vm.md`). Durmuş makine sadece disk ücreti öder.
- Makinede her gece otomatik kapanma vardır; kaldırmayın. 01:55'ten 06:55'e kadar her saat kontrol edilir ve
  makine 5 dakika sonra kapanır. Geç saatte çalışıyorsanız terminalde `uyanik-kal` yazın: kapanma 1 saat ertelenir.
  5 dakikalık uyarı gelmişse, yani kapanma başlamışsa, `uyanik-kal` onu da iptal eder. Daha uzun çalışacaksanız
  1 saat sonra tekrar yazın. Uyarı sadece açık terminal pencerelerine yazılır, masaüstünde ayrı bir bildirim
  çıkmaz; geç çalışacaksanız önceden yazın.
- Makineyi **durdurmadan önce** terminalde `kim-var` yazın: bağlı kullanıcıları, çalışan ROS/Gazebo süreçlerini ve
  kimin kaç çekirdek kullandığını gösterir. Başka biri çalışıyorsa durdurmayın, takıma yazın. Konsoldaki **Reset** düğmesini kullanmayın: fişi çekmek
  gibidir, herkesin kaydedilmemiş işi gider.
- Herkesin ROS master ve Gazebo portu ayrıdır (kendi portunuzu `echo $ROS_MASTER_URI` ile görün; Lab 3, Part 2'deki
  yalıtımın aynısı). Bu yüzden birbirinizin topic'lerini görmez, birbirinizin robotunu yanlışlıkla sürmezsiniz.
  Birinin simülasyonuna bakmak için kendi terminalinizde onun portunu `export ROS_MASTER_URI=...` ile ayarlayın.
- Herkes makineye **kendi Linux kullanıcısıyla** bağlanır (`gcloud compute ssh <isim>@me48b-sim`, ör. `yusuf@`,
  `kayra@`, `yalin@`) ve GitHub'a kendi hesabıyla `gh auth login` yapar. Böylece herkesin dosyaları, GitHub girişi
  ve commit'leri ayrı kalır. Kurulum script'ini her kişi kendi kullanıcısıyla bir kez çalıştırır.
- **Aynı anda en fazla 2 simülasyon** çalışır (`docs/decisions.md` K-023). Simülasyon başlatmadan önce `kim-var` ile
  kaç simülasyon açık olduğuna bakın; 2 açıksa birinin bitmesini bekleyin.
- **Kameraya ya da ölçüme bağlı işler tek başına** çalıştırılır: AprilTag ayarı, robot ışığı testi, hız (RTF) ve
  doğruluk ölçümleri, değerlendirme deneyleri. İki simülasyon açıkken kamera ~8 Hz'den 2–3 Hz'e düşüyor. Bu işlerden
  önce gruba "ölçüm yapıyorum, ~20 dk tek kalayım" gibi bir mesaj yazılır.
- İşlemci kişi başına **adil paylaşılır** (`docs/decisions.md` K-022): herkesin bütün süreçleri tek paket sayılır;
  makinede tek kişi varsa bütün çekirdekleri kullanabilir. Fazla iş açan kişi sadece kendi payını böler.
- Makineyi büyütmek, yeni makine açmak ya da GPU eklemek takımca karar verilmeden yapılmaz.
- Bütçe uyarıları 25 ve 45 dolardadır. 45 dolar uyarısı gelirse takıma haber verin.
- Sanal makine geçicidir: kod, ayar ve kurulum adımları her zaman GitHub'a gönderilir.

## Sanal makinede çalışma önerileri (kural değil)

Bunlar zorunlu değil ama işi kolaylaştırır. Claude, bunlara uyulmadığını görürse (ör. uzun bir simülasyon tmux
dışında başlatılıyorsa) hatırlatır.

- Komut satırı işleri (`roslaunch`, `rostopic`, `catkin_make`, `git`) için SSH terminali yeterlidir. Uzak masaüstü
  sadece pencereli programlar (RViz, Gazebo penceresi, rqt) için gerekir.
- SSH terminalinde başlatılan program, pencere kapanınca ya da bağlantı kopunca durur. Uzun süren işleri `tmux`
  içinde çalıştırın (HW2'deki gibi): `tmux new -s sim` ile açın, `Ctrl+B` sonra `D` ile ayrılın,
  `tmux attach -t sim` ile geri dönün.
- SSH terminali ile uzak masaüstü terminali aynı kullanıcıdır ve aynı ROS master'a bağlanır: simülasyonu SSH'ta
  (tmux içinde) başlatıp RViz'i uzak masaüstünde açabilirsiniz.
- Kod düzenlemek için VS Code'un Remote-SSH eklentisi kullanılabilir; kendi bilgisayarınızda ROS kurmanız gerekmez.

## GitHub kuralları

- **Her değişiklikten önce `git pull`** yapılır; başkasının gönderdiği değişiklik üzerine yazılmaz.
- Herkes kendi dalında çalışır: `isim/konu` (ör. `yusuf/victim-localizer`).
- Kişinin **kendi dalına** commit ve push için onay beklenmez.
- **`main`'e push** etmeden önce o kişiye sorulur, onay gelince push edilir.
- **Bir dalı `main`'e birleştirmeden (merge)** önce o kişiye sorulur, onay gelince birleştirilir.
- Diğer takım arkadaşlarının incelemesi beklenmez.
- **Dallar kısa ömürlü olur**, `main`'den uzun süre ayrı kalmaz:
  - Bir iş bittiğinde, bir problem çözüldüğünde ya da anlamlı bir ara noktaya (checkpoint) gelindiğinde, Claude o
    dalı `main`'e birleştirmeyi **hatırlatır** ve onay ister. Kişi unutsa bile Claude hatırlatmayı atlamaz.
  - `main`'e başkası yeni bir şey birleştirdiyse, devam etmeden önce kendi dalı `main`'in son haliyle güncellenir
    (`git pull origin main`); çakışmalar küçükken çözülür.
- Küçük ve anlamlı commit'ler, açıklayıcı mesajlar.
- Git'e girmeyenler:
  - `build/`, `devel/`, `__pycache__/`
  - rosbag ve videolar (Drive / Cloud Storage'da tutulur)
  - 100 MB üstü dosyalar ve indirilen büyük maden modelleri (indirme script'i ile alınır)
  - Anahtar, şifre ve token içeren her şey
- Git'e girenler: kod, launch dosyaları, YAML ayarları, RViz ayarları, dünya (.world) dosyaları, küçük modeller,
  haritalar (.pgm/.yaml), kurulum script'leri, sonuç tabloları ve rapor şekilleri.
- Satır sonları `.gitattributes` ile LF'ye sabitlenmiştir; Windows'ta düzenlenen dosyalar Linux'ta sorunsuz çalışır.

## TODO.md kuralları

`TODO.md` takımın ortak iş listesidir; kimin ne yaptığını herkes oradan görür.

- **Bir işe başlamadan önce** `TODO.md` okunur: o işi başkası almış mı (🔄 ve isim) kontrol edilir.
  İşe başlayınca satır 🔄 yapılır ve sorumlu sütununa isim yazılır.
- **İş bittiğinde ya da bir ara noktaya (checkpoint) gelindiğinde** satır güncellenir (✅ ya da 🔄 ile kısa durum).
  Bu güncelleme işin yapıldığı **aynı dalda**, `main`'e birleştirmeden önce yapılır; böylece birleştirme durum
  değişikliğini de taşır.
- **Yeni bir iş çıktığında** satır eklenir. Özellikle bir takım arkadaşının yapması gereken işler (ör. kurulum
  script'ini yeniden çalıştırmak, bir daveti kabul etmek) mutlaka yazılır ki unutulmasın.
- Claude, bir dal `main`'e birleştirilmek üzereyken ilgili `TODO.md` satırı güncellenmemişse bunu **hatırlatır**;
  birleştirme hatırlatmasında olduğu gibi kişi unutsa bile atlamaz.

## Kararlar (`docs/decisions.md`)

Projede alınan **her karar** `docs/decisions.md` dosyasına yazılır: neye karar verildiği, hangi seçenekler arasında
kalındığı ve neden bu seçildiği. Nasıl yazılacağı (ne zaman, numara, durum, şablon) dosyanın başındaki kurallardadır.

- Birden fazla seçenek arasından seçim yapıldığında, geri alması zor bir şey yapıldığında, karar başka bir takım
  üyesinin işini etkilediğinde ya da plandan veya bir kuraldan sapıldığında kayıt açılır.
- Kayıt, kararla **aynı dalda** yazılır ve işle birlikte `main`'e birleştirilir.
- **Bir öneri yapmadan ya da yeni bir yol seçmeden önce** Claude `docs/decisions.md`'ye bakar: konu daha önce karara
  bağlandıysa ona uyar ya da değiştirmeyi kullanıcıya açıkça önerir (eski kayıt silinmez, "Değiştirildi" yapılır).
- Claude bir karar alındığında kaydı yazmayı, bir dal `main`'e birleştirilmek üzereyken kayıt eksikse bunu
  **hatırlatır**; kişi unutsa bile atlamaz.
