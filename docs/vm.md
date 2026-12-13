# Sanal makine (Google Cloud)

Simülasyon makinesi: `me48b-sim`, proje `me48b-project`, bölge `europe-west1-b`.
Kredi kuralları için `CLAUDE.md` dosyasındaki "Google Cloud kredisini koruma kuralları" bölümüne bakın.

Aşağıdaki komutlar kendi bilgisayarınızda çalışır. Windows PowerShell'de `gcloud` yerine `gcloud.cmd` yazın
(PowerShell script çalıştırmayı engellediği için).

## Günlük kullanım

```bash
# Başlat
gcloud compute instances start me48b-sim --zone=europe-west1-b

# Bağlan (kendi adınızla: yusuf, kayra, yalin)
gcloud compute ssh <isim>@me48b-sim --zone=europe-west1-b

# Durdurmadan önce makinede başka çalışan var mı?
kim-var

# Durdur (iş bitince mutlaka)
gcloud compute instances stop me48b-sim --zone=europe-west1-b
```

Makineyi içeriden de durdurabilirsiniz: SSH ya da uzak masaüstü terminalinde `sudo shutdown -h now`.
Google makineyi "durdu" sayar ve saatlik ücret biter; `instances stop` ile aynı etki.

Makinede:
- `uyanik-kal`: gece otomatik kapanmayı 1 saat erteler, başlamış kapanmayı iptal eder.
- `kim-var`: bağlı kullanıcıları, çalışan ROS/Gazebo süreçlerini ve kimin kaç çekirdek kullandığını gösterir
  (2 saniye ölçer).
- İşlemci kişi başına adil paylaşılır (systemd `CPUWeight`, kurulum script'i ayarlar). Aynı anda en fazla
  2 simülasyon; kameraya ya da ölçüme bağlı işler tek başına (kurallar `CLAUDE.md`, gerekçe `docs/decisions.md`
  K-022, K-023).
- Uzak masaüstü: Chrome'da https://remotedesktop.google.com/access → `me48b-sim` → PIN.
  Sadece pencereli programlar (RViz, Gazebo penceresi, rqt) için gerekir; diğer her şey SSH terminalinde yapılır.
- SSH terminalinde başlattığınız bir program, pencereyi kapatınca ya da bağlantı kopunca durur. Uzun süren işleri
  `tmux` içinde çalıştırın (HW2'deki gibi): `tmux new -s sim` ile açın, `Ctrl+B` sonra `D` ile ayrılın,
  `tmux attach -t sim` ile geri dönün.
- SSH terminali ile uzak masaüstü terminali aynı kullanıcıdır, aynı ROS master'a bağlanır: simülasyonu SSH'ta
  başlatıp RViz'i uzak masaüstünde açabilirsiniz.

## Simülasyonu çalıştırma

```bash
# SSH terminalinde, tmux içinde: Gazebo (penceresiz) + Husky + sensörler
tmux new -s sim
roslaunch me48b_bringup sim.launch          # Ctrl+B, D ile ayrılın

# Uzak masaüstü terminalinde: RViz (robot, LiDAR, kamera görüntüsü, EKF odometrisi)
roslaunch me48b_bringup view.launch

# Herhangi bir terminalde: klavyeyle sürüş (WASD ya da ok tuşları, basılı tutun; boşluk dur, r/f hız)
roslaunch me48b_bringup teleop.launch

# Harita çıkarmak (SLAM): sim.launch açıkken
roslaunch me48b_navigation slam.launch
roslaunch me48b_navigation view_slam.launch     # view.launch yerine: RViz'de harita, sabit frame "map"
rosrun map_server map_saver -f ~/me48b_results/harita    # haritayı .pgm + .yaml olarak kaydet

# Konum hatasını ölçmek (ground truth; ölçüm işi, tek başına: CLAUDE.md)
roslaunch me48b_navigation ground_truth.launch                  # SLAM yokken
roslaunch me48b_navigation ground_truth.launch frame_id:=map    # SLAM açıkken
```

- Varsayılan dünya `me48b_worlds/worlds/test_tunnel.world`: maden dünyası seçilene kadar kullanılan L şeklinde
  küçük bir tünel. Başka dünya: `sim.launch world:=/tam/yol/dunya.world`.
- Gazebo penceresi gerekirse uzak masaüstünde `sim.launch gui:=true` (yavaş: GPU yok).
- Sensör konuları: `/front/scan` (LiDAR), `/camera/image_raw`, `/imu/data`, `/odometry/filtered` (EKF).
  Husky modelinde bir GPS eklentisi de var (`/navsat/fix`); proje GPS'siz olduğu için hiçbir node onu kullanmaz.
- Penceresiz Gazebo'da kamera görüntü çizebilmek için bir ekrana ihtiyaç duyar; `sim.launch` bunun için kişiye
  ayrı görünmez bir ekran (Xvfb) açar. Numarası `~/.bashrc`'deki `ME48B_SIM_DISPLAY`'dir (kurulum script'i yazar).
- Ölçüm (2026-12-12, test tüneli, penceresiz): gerçek zaman faktörü 0.98–1.00, gzserver yaklaşık 1 çekirdek,
  LiDAR/IMU/EKF 50 Hz, kamera ~8 Hz (10 Hz istenir; görüntü GPU olmadan işlemcide çiziliyor).
  Pencereli çalışmada (boş dünya, 2026-12-02) gerçek zaman faktörü 0.92 ve pencere 3 FPS'nin altındaydı.
- Aynı anda birden fazla simülasyon (2026-12-13, adil pay açık): 2 simülasyonda gerçek zaman faktörü ~0.93, kamera
  2–3 Hz; 3 simülasyonda ~0.75.

## Her takım üyesi için bir kerelik kurulum

1. Bilgisayarınıza gcloud CLI kurun ve giriş yapın (`gcloud auth login`), projeyi seçin:
   `gcloud config set project me48b-project`.
2. Kendi adınızla bağlanın: `gcloud compute ssh <isim>@me48b-sim --zone=europe-west1-b`.
   İlk bağlantıda SSH anahtarı oluşturulur ve makinede kullanıcınız açılır.
3. Makinede GitHub'a kendi hesabınızla girin ve git kimliğinizi ayarlayın:
   ```bash
   gh auth login            # GitHub.com → HTTPS → Yes → Login with a web browser
   git config --global user.name "Adınız Soyadınız"
   git config --global user.email "github-e-postanız"
   ```
4. Depoyu klonlayıp kurulum script'ini çalıştırın (sistem paketleri kurulu olduğu için birkaç dakika sürer):
   ```bash
   mkdir -p ~/catkin_ws && gh repo clone EkremYlc/me48b-project ~/catkin_ws/src
   bash ~/catkin_ws/src/scripts/setup_vm.sh
   ```
5. Uzak masaüstü: kendi bilgisayarınızda Chrome'da https://remotedesktop.google.com/headless → Begin → Next →
   Authorize. Verilen "Debian Linux" komutunu makinenin SSH penceresine yapıştırın ve 6 haneli PIN belirleyin.
   - Klavye standart **Türkçe Q** olarak gelir. Başka bir klavye kullanıyorsanız Applications → Settings →
     Keyboard → Layout'tan değiştirin. **İkinci bir düzen eklemeyin:** uzak masaüstünde aktif düzen US'te takılı
     kalabiliyor ve ğ tuşu `[` yazıyor.
   - Terminal için menüdeki **Terminal Emulator**'ı kullanın (xfce4-terminal). Eski `xterm` Türkçe harf yazmıyor.

## Makineyi sıfırdan oluşturma

Sadece makine silinirse ya da yeni bir projeye taşınırsa gerekir. Ubuntu 20.04 imajları Google'da "deprecated"
olduğu için imaj adı tarihle sabitlenmiştir (`ubuntu-2004-lts` aile adı artık çalışmıyor).

```bash
gcloud compute instances create me48b-sim \
  --project=me48b-project --zone=europe-west1-b \
  --machine-type=e2-standard-4 \
  --image=ubuntu-2004-focal-v20250606 --image-project=ubuntu-os-cloud \
  --boot-disk-size=50GB --boot-disk-type=pd-balanced \
  --labels=team=me48b
```

Ardından ilk kullanıcı `scripts/setup_vm.sh` dosyasını makineye kopyalayıp çalıştırır
(`gcloud compute scp scripts/setup_vm.sh <isim>@me48b-sim:setup_vm.sh --zone=europe-west1-b`, sonra
makinede `bash setup_vm.sh`). Depo özel olduğu için ilk çalıştırma depoyu klonlayamaz; 3. ve 4. adımlarla devam edin.
