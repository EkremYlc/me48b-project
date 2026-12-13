#!/usr/bin/env bash
# =============================================================================
# ME48B maden arama robotu: ortam kurulum script'i
#
# Boş bir Ubuntu 20.04 makinesine ROS Noetic, Gazebo 11 ve projenin kullandığı
# bütün ROS paketlerini kurar. Google Cloud sanal makinesinde ayrıca uzak
# masaüstünü (XFCE + Chrome Remote Desktop) ve gece otomatik kapanmayı kurar.
# Depo içinden çalıştırılırsa catkin workspace'i de derler.
#
# Kullanım (depo ~/catkin_ws/src olarak klonlanmışsa):
#   bash ~/catkin_ws/src/scripts/setup_vm.sh
#
# İki kez çalıştırmak sorun çıkarmaz: kurulu olanları atlar.
# Elle yapılan her yeni kurulum adımı bu dosyaya da eklenmelidir.
# =============================================================================

# -e: bir komut hata verirse dur, -u: tanımsız değişken hatadır,
# -o pipefail: boru (|) içindeki bir komut hata verirse de dur.
set -euo pipefail

log() { echo; echo "=== $* ==="; }

# apt kurulumu, kurulum sırasında soru sormasın (ör. klavye düzeni sorusu)
apt_install() { sudo DEBIAN_FRONTEND=noninteractive apt-get install -y "$@"; }

# -----------------------------------------------------------------------------
# 0. Ön kontroller
# -----------------------------------------------------------------------------
if [[ "$(. /etc/os-release && echo "$VERSION_CODENAME")" != "focal" ]]; then
  echo "HATA: Bu script Ubuntu 20.04 (focal) içindir; ROS Noetic başka sürüme apt ile kurulmaz." >&2
  exit 1
fi
if [[ $EUID -eq 0 ]]; then
  echo "HATA: Script'i root olarak değil, kendi kullanıcınla çalıştır; gerekince sudo kendisi ister." >&2
  exit 1
fi

# Google Cloud sanal makinesinde miyiz? (WSL2 ya da yerel makinede bazı adımlar atlanır)
ON_GCE=false
if grep -q "Google Compute Engine" /sys/class/dmi/id/product_name 2>/dev/null; then
  ON_GCE=true
fi
echo "Google Cloud sanal makinesi: $ON_GCE"

# -----------------------------------------------------------------------------
# 1. Saat dilimi, gece otomatik kapanma ve işlemci adil paylaşımı (sadece Google Cloud)
#    Makine içeriden kapanınca Google'da "durdu" olur ve saatlik ücret biter.
# -----------------------------------------------------------------------------
if $ON_GCE; then
  log "1/7 Saat dilimi (İstanbul), gece otomatik kapanma, işlemci adil paylaşımı"
  sudo timedatectl set-timezone Europe/Istanbul

  # Kapatma script'i: son 60 dakikada 'uyanik-kal' çalıştırıldıysa kapatmaz.
  # Çalıştırılmadıysa SSH terminallerine uyarı yazar ve 5 dakika sonra kapatır.
  sudo tee /usr/local/sbin/me48b-nightly-shutdown > /dev/null << 'EOF'
#!/bin/sh
if [ -n "$(find /var/lib/me48b-stay-awake -mmin -60 2> /dev/null)" ]; then
  exit 0
fi
/sbin/shutdown -h +5 "ME48B: auto-shutdown in 5 minutes. Save your work, or run 'uyanik-kal' to postpone 1 hour."
EOF
  sudo chmod 755 /usr/local/sbin/me48b-nightly-shutdown

  # 'uyanik-kal' komutu: kapanmayı 1 saat erteler, bekleyen kapanmayı iptal eder.
  sudo tee /usr/local/bin/uyanik-kal > /dev/null << 'EOF'
#!/bin/sh
sudo touch /var/lib/me48b-stay-awake
sudo shutdown -c 2> /dev/null || true
echo "Otomatik kapanma 1 saat ertelendi. Daha uzun çalışacaksan 1 saat sonra tekrar çalıştır."
EOF
  sudo chmod 755 /usr/local/bin/uyanik-kal

  # 'kim-var' komutu: makineyi durdurmadan önce başka çalışan var mı diye bakmak için.
  sudo tee /usr/local/bin/kim-var > /dev/null << 'EOF'
#!/bin/sh
echo "Açık terminaller (her terminal ayrı satır; bir kişi birden fazla görünebilir):"
who | awk '{src = ($NF ~ /^\(/) ? $NF : "(yerel)"; gsub(/[()]/, "", src);
            kind = (src ~ /^:/) ? "uzak masaüstü terminali" : "SSH, " src;
            printf "  %-10s %s %s  %s\n", $1, $3, $4, kind}'
echo
echo "Çalışan ROS / Gazebo süreçleri (kullanıcı, süre, program):"
# gazebo_ros başlatıcısı ve asıl program aynı adı taşıyor; her kullanıcı+program bir kez gösterilsin
procs=$(ps -eo user:12,etime,comm --no-headers \
  | grep -E "rosmaster|roslaunch|gzserver|gzclient|rviz" | sort -u -k1,1 -k3,3)
if [ -n "$procs" ]; then echo "$procs"; else echo "  yok"; fi
echo
echo "İşlemci kullanımı (son 2 saniye; makinede $(nproc) çekirdek var, adil payda herkes eşit):"
# Kullanıcı başına (user-<UID>.slice; SSH ve uzak masaüstündeki her şey dahil) çekirdeğin CPU sayacı 2 saniye
# arayla iki kez okunur; fark / 2 s = kullanılan çekirdek. (systemd-cgtop bu makinede, cgroup v1'de, CPU
# sütununu doldurmuyor.) Sayaç cgroup v1'de nanosaniye (cpuacct.usage), v2'de mikrosaniye (cpu.stat).
cpu_snapshot() {
  for d in /sys/fs/cgroup/cpu,cpuacct/user.slice/user-*.slice; do
    [ -f "$d/cpuacct.usage" ] && echo "${d##*/user-} $(cat "$d/cpuacct.usage")"
  done
  for d in /sys/fs/cgroup/user.slice/user-*.slice; do
    [ -f "$d/cpu.stat" ] && echo "${d##*/user-} $(awk '/^usage_usec/ {printf "%.0f", $2 * 1000}' "$d/cpu.stat")"
  done
}
before=$(cpu_snapshot); sleep 2; after=$(cpu_snapshot)
cpu=$(printf '%s\n--\n%s\n' "$before" "$after" \
  | awk '$1 == "--" { second = 1; next }
         { sub(/\.slice$/, "", $1) }
         !second { start[$1] = $2; next }
         ($1 in start) { c = ($2 - start[$1]) / 2e9; if (c >= 0.01) print $1, c }' | sort -k2 -nr)
if [ -n "$cpu" ]; then
  echo "$cpu" | while read -r uid cores; do
    name=$(getent passwd "$uid" | cut -d: -f1)
    printf "  %-10s %4.2f çekirdek\n" "${name:-uid $uid}" "$cores"
  done
else
  echo "  yok"
fi
EOF
  sudo chmod 755 /usr/local/bin/kim-var

  # Kontrol saatleri: 01:55, 02:55, ..., 06:55 (cron alanları: dakika saat gün ay haftagünü)
  echo '55 1-6 * * * root /usr/local/sbin/me48b-nightly-shutdown' \
    | sudo tee /etc/cron.d/me48b-nightly-shutdown > /dev/null
  sudo systemctl restart cron   # cron yeni saat dilimini görsün

  # İşlemci adil paylaşımı (docs/decisions.md): her kullanıcının bütün süreçleri (SSH ve uzak masaüstü dahil,
  # ikisi de user-<UID>.slice altında) tek paket sayılır ve işlemci kişi başına eşit bölünür. Sabit sınır yok:
  # makinede tek kişi çalışıyorsa bütün çekirdekleri kullanabilir. Tek ayar herkes için geçerlidir.
  sudo mkdir -p /etc/systemd/system/user-.slice.d
  printf '[Slice]\nCPUAccounting=yes\nCPUWeight=100\n' \
    | sudo tee /etc/systemd/system/user-.slice.d/50-me48b-cpu.conf > /dev/null
  sudo systemctl daemon-reload
  # Açık oturumlara hemen uygula (yeniden başlatma gerekmez, çalışan programlar kapanmaz)
  for slice in $(systemctl list-units 'user-*.slice' --no-legend --plain | awk '{print $1}'); do
    sudo systemctl set-property --runtime "$slice" CPUAccounting=yes CPUWeight=100
  done
else
  log "1/7 Google Cloud değil: otomatik kapanma atlandı"
fi

# -----------------------------------------------------------------------------
# 2. ROS apt deposu ve imza anahtarı
#    Eski anahtarın süresi 2025-06-01'de doldu. Yeni yöntem ros-apt-source
#    paketi: anahtarı kurar ve ileride değişirse apt ile günceller.
#    Kaynak: https://github.com/ros-infrastructure/ros-apt-source
# -----------------------------------------------------------------------------
log "2/7 ROS apt deposu (ros-apt-source)"
sudo apt-get update
apt_install curl gnupg ca-certificates

if ! dpkg -s ros-apt-source > /dev/null 2>&1; then
  # Eski yöntemden kalmış, süresi dolmuş depo tanımları varsa kaldır
  sudo rm -f /etc/apt/sources.list.d/ros-latest.list /etc/apt/sources.list.d/ros1-latest.list
  ROS_APT_SOURCE_VERSION=1.3.0
  curl -fL -o /tmp/ros-apt-source.deb \
    "https://github.com/ros-infrastructure/ros-apt-source/releases/download/${ROS_APT_SOURCE_VERSION}/ros-apt-source_${ROS_APT_SOURCE_VERSION}.focal_all.deb"
  sudo dpkg -i /tmp/ros-apt-source.deb
  rm -f /tmp/ros-apt-source.deb
fi
sudo apt-get update

# -----------------------------------------------------------------------------
# 3. ROS Noetic ve projenin ROS paketleri
# -----------------------------------------------------------------------------
log "3/7 ROS Noetic desktop-full ve proje paketleri (en uzun adım)"
# desktop-full: ROS çekirdeği, Gazebo 11, RViz, rqt, gazebo_ros
apt_install ros-noetic-desktop-full

ROS_PACKAGES=(
  ros-noetic-husky-simulator        # Husky'nin Gazebo modeli ve kontrolcüsü
  ros-noetic-husky-desktop          # Husky için RViz ayarları
  ros-noetic-gmapping               # SLAM (ilk tercih)
  ros-noetic-slam-toolbox           # SLAM (harita büyürse yedek)
  ros-noetic-robot-localization     # EKF: tekerlek odometrisi + IMU
  ros-noetic-navigation             # move_base, global_planner, DWA, map_server
  ros-noetic-explore-lite           # frontier tabanlı keşif
  ros-noetic-apriltag-ros           # AprilTag ile kazazede tespiti
  ros-noetic-teleop-twist-keyboard  # klavyeyle elle sürüş
)
apt_install "${ROS_PACKAGES[@]}"

# -----------------------------------------------------------------------------
# 4. Geliştirme araçları: rosdep, derleme araçları, git, GitHub CLI
# -----------------------------------------------------------------------------
log "4/7 Geliştirme araçları"
apt_install python3-rosdep python3-rosinstall python3-rosinstall-generator \
  python3-wstool build-essential git wget
# Xvfb: penceresiz Gazebo'da kameranın görüntü çizebilmesi için görünmez ekran (sim.launch açar).
apt_install xvfb

# GitHub CLI (gh): özel depoyu klonlamak ve push için tarayıcıdan giriş.
# Kaynak: https://github.com/cli/cli/blob/trunk/docs/install_linux.md
if ! command -v gh > /dev/null; then
  sudo mkdir -p -m 755 /etc/apt/keyrings
  out=$(mktemp)
  wget -nv -O"$out" https://cli.github.com/packages/githubcli-archive-keyring.gpg
  sudo tee /etc/apt/keyrings/githubcli-archive-keyring.gpg < "$out" > /dev/null
  rm -f "$out"
  sudo chmod go+r /etc/apt/keyrings/githubcli-archive-keyring.gpg
  echo "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/githubcli-archive-keyring.gpg] https://cli.github.com/packages stable main" \
    | sudo tee /etc/apt/sources.list.d/github-cli.list > /dev/null
  sudo apt-get update
  apt_install gh
fi

# -----------------------------------------------------------------------------
# 5. rosdep: package.xml'lerdeki bağımlılıkları otomatik kuran araç
# -----------------------------------------------------------------------------
log "5/7 rosdep"
if [[ ! -f /etc/ros/rosdep/sources.list.d/20-default.list ]]; then
  sudo rosdep init
fi
# Noetic EOL olduğu için rosdep onu varsayılan olarak atlıyor; bu bayrak gerekli.
rosdep update --include-eol-distros

# -----------------------------------------------------------------------------
# 6. Uzak masaüstü: XFCE + Chrome Remote Desktop (sadece Google Cloud)
#    Kaynak: https://docs.cloud.google.com/architecture/chrome-desktop-remote-on-compute-engine
# -----------------------------------------------------------------------------
if $ON_GCE; then
  log "6/7 Uzak masaüstü (XFCE + Chrome Remote Desktop)"
  if [[ ! -f /etc/apt/sources.list.d/chrome-remote-desktop.list ]]; then
    curl -fsSL https://dl.google.com/linux/linux_signing_key.pub \
      | sudo gpg --dearmor --yes -o /etc/apt/trusted.gpg.d/chrome-remote-desktop.gpg
    echo "deb [arch=amd64] https://dl.google.com/linux/chrome-remote-desktop/deb stable main" \
      | sudo tee /etc/apt/sources.list.d/chrome-remote-desktop.list > /dev/null
    sudo apt-get update
  fi
  # xscreensaver gerekli: XFCE'nin varsayılan kilit ekranı CRD ile çalışmıyor
  # xfce4-terminal: xfce4 paketi bunu kurmuyor; yoksa menüdeki "Terminal Emulator" eski xterm'i açıyor
  # ve xterm Türkçe harfleri (ğ, ü, ş, ...) yazmıyor.
  apt_install xfce4 xfce4-terminal desktop-base dbus-x11 xscreensaver
  # Ekran koruyucu animasyonu kapalı (herkes için; docs/decisions.md): boşta kalan oturumda animasyon işlemcinin
  # üçte birine kadar yiyordu. Paket kalıyor (yukarıdaki kilit ekranı sebebi), sadece sistem varsayılanı "off".
  # Kişisel ~/.xscreensaver dosyası olan bunu ezebilir. Açık oturumlar yeni ayarı bir sonraki oturumda alır.
  sudo sed -i 's/^\*mode:.*/*mode:\t\t\toff/' /etc/X11/app-defaults/XScreenSaver

  # CRD 159 ve sonrası Ubuntu 22.04+ istiyor (glibc >= 2.34; 20.04'te 2.31 var).
  # 157, 20.04 ile uyumlu son sürüm: onu kurup apt'nin yükseltmesini engelliyoruz (hold).
  CRD_VERSION=157.0.8103.19
  if dpkg -s chrome-remote-desktop > /dev/null 2>&1 \
     || apt_install "chrome-remote-desktop=${CRD_VERSION}"; then
    sudo apt-mark hold chrome-remote-desktop > /dev/null
    # CRD bağlanınca XFCE masaüstünü açsın
    echo "exec /etc/X11/Xsession /usr/bin/xfce4-session" \
      | sudo tee /etc/chrome-remote-desktop-session > /dev/null
    # Açılışta herkesin CRD servisi aynı anda başlarsa hepsi aynı ekran numarasını (:20) kapmaya çalışır ve
    # kaybeden servis çöker. Servisleri kullanıcıya göre 10'ar saniye arayla başlat (UID 1001: 0 s, 1002: 10 s...).
    # Tek ayar herkesin servisi için geçerlidir; script'i bir kişinin çalıştırması yeter.
    sudo mkdir -p /etc/systemd/system/chrome-remote-desktop@.service.d
    sudo tee /etc/systemd/system/chrome-remote-desktop@.service.d/me48b-stagger.conf > /dev/null << 'EOF'
[Service]
ExecStartPre=/bin/sh -c 'd=$$(( ($$(id -u %i) - 1001) * 10 )); [ $$d -gt 0 ] && sleep $$d; exit 0'
EOF
    sudo systemctl daemon-reload
  else
    echo "UYARI: chrome-remote-desktop ${CRD_VERSION} kurulamadı (Google depodan kaldırmış olabilir)."
    echo "       Uzak masaüstü için başka bir çözüm gerekiyor (ör. xrdp); kurulumun geri kalanı devam ediyor."
  fi
  # Makinede ekran yok; yerel giriş ekranı servisi gereksiz
  sudo systemctl disable lightdm.service 2> /dev/null || true

  # Uzak masaüstü klavyesi: standart Türkçe Q, tek düzen. Varsayılan US'tir; ikinci bir düzen eklenince
  # CRD'de aktif düzen US'te takılı kalabiliyor (ğ tuşu "[" yazıyor). Kullanıcı kendi ayarını
  # yapmışsa (dosya varsa) dokunulmaz.
  KBD_XML="$HOME/.config/xfce4/xfconf/xfce-perchannel-xml/keyboard-layout.xml"
  if [[ ! -f "$KBD_XML" ]]; then
    mkdir -p "$(dirname "$KBD_XML")"
    cat > "$KBD_XML" << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>

<channel name="keyboard-layout" version="1.0">
  <property name="Default" type="empty">
    <property name="XkbDisable" type="bool" value="false"/>
    <property name="XkbLayout" type="string" value="tr"/>
    <property name="XkbVariant" type="string" value=""/>
    <property name="XkbModel" type="string" value="pc105"/>
  </property>
</channel>
EOF
  fi
else
  log "6/7 Google Cloud değil: uzak masaüstü atlandı"
fi

# -----------------------------------------------------------------------------
# 7. Ortam değişkenleri ve catkin workspace
# -----------------------------------------------------------------------------
log "7/7 ~/.bashrc ve catkin workspace"

# Bu script depo içindeyse depo = <workspace>/src olmalı
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
REPO_DIR="$(dirname "$SCRIPT_DIR")"
if [[ -f "$REPO_DIR/me48b_bringup/package.xml" && "$(basename "$REPO_DIR")" == "src" ]]; then
  WS_DIR="$(dirname "$REPO_DIR")"
  REPO_FOUND=true
else
  WS_DIR="$HOME/catkin_ws"
  REPO_FOUND=false
fi

# ~/.bashrc içindeki me48b bloğu her çalıştırmada silinip baştan yazılır,
# böylece satırlar hem tekrarlanmaz hem de hep doğru sırada olur.
touch ~/.bashrc
sed -i '/^# >>> me48b >>>$/,/^# <<< me48b <<<$/d' ~/.bashrc
cat >> ~/.bashrc << EOF
# >>> me48b >>>
# setup_vm.sh tarafından yazıldı; değiştirmek için script'i düzenleyin.
source /opt/ros/noetic/setup.bash
if [ -f "$WS_DIR/devel/setup.bash" ]; then source "$WS_DIR/devel/setup.bash"; fi
# Her kullanıcının ayrı ROS master'ı ve ayrı Gazebo'su olsun (Lab 3, Part 2'deki yalıtım gibi):
# UID'si 1000 olan kullanıcı varsayılan portları (11311 / 11345) alır, sonrakiler birer artar.
# (Gazebo'nun setup.sh dosyası ve gazebo_ros başlatıcısı önceden ayarlanmış GAZEBO_MASTER_URI'yi korur.)
export ROS_MASTER_URI=http://localhost:\$((11311 + \$(id -u) - 1000))
export GAZEBO_MASTER_URI=http://localhost:\$((11345 + \$(id -u) - 1000))
# Penceresiz Gazebo'da kameranın çizilmesi için sim.launch'un açtığı görünmez ekranın numarası (kişiye ayrı).
export ME48B_SIM_DISPLAY=:\$((90 + \$(id -u) - 1000))
# <<< me48b <<<
EOF

if $REPO_FOUND; then
  # ROS'un setup.bash dosyası tanımsız değişken kullanıyor; -u'yu geçici kapat
  set +u
  source /opt/ros/noetic/setup.bash
  set -u
  rosdep install --from-paths "$REPO_DIR" --ignore-src --rosdistro noetic -r -y
  (cd "$WS_DIR" && catkin_make)
  echo "Workspace derlendi: $WS_DIR"
else
  echo "Depo <workspace>/src olarak bulunamadı; workspace adımı atlandı."
  echo "Depoyu klonlamak için:"
  echo "  gh auth login"
  echo "  mkdir -p ~/catkin_ws && gh repo clone EkremYlc/me48b-project ~/catkin_ws/src"
  echo "  bash ~/catkin_ws/src/scripts/setup_vm.sh"
fi

# -----------------------------------------------------------------------------
log "Kurulum bitti"
if $ON_GCE; then
  echo "Uzak masaüstü için kendi bilgisayarında https://remotedesktop.google.com/headless"
  echo "adresine git, verilen komutu bu makinenin SSH penceresine yapıştır."
fi
echo "Yeni terminal aç (ya da 'source ~/.bashrc') ki ROS komutları tanınsın."
