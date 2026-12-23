<p align="center">
  <img src="https://user-images.githubusercontent.com/58959408/232639433-cb0aea21-66f0-4508-a771-85e2089c5a87.gif" width="100%" alt="Pixel art developer at a desk">
</p>

<p align="right"><a href="README.md">English</a> · <b>Türkçe</b></p>

<h1 align="center">Merhaba 👋, ben Muhammed Talha Yayla</h1>
<h3 align="center">Yapay Zeka ve Bilgisayarlı Görü Mühendisi · Endüstriyel AI</h3>

<p align="center">
  <a href="https://mtalhayayla.github.io/"><img src="https://img.shields.io/badge/Portfolio-100028?style=for-the-badge" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/muhammed-talha-yayla/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn"></a>
  <a href="mailto:talha.muhammed.yayla@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

Bilgisayarlı görü sistemlerini ilk kamera denemesinden çalışan üretim hattına kadar götürüyorum. Şu an **İLGE AI**'de görsel denetim ve süreç kontrol sistemleri geliştiriyorum. Öncesinde **AISOFT**'ta fabrikalarda çalışan sistemler devreye aldım.

<p><picture><source media="(max-width: 767px)" srcset="assets/tr/impact-mobile.svg"><img src="assets/tr/impact.svg" width="100%" alt="Sonuçlar: cam testi 15 dakikadan 1,38 dakikaya, kapak ve dolum hatasında %97,9 doğruluk, saatte 45.000 şişe tasarım hızı, 700+ otomatik test"></picture></p>

## 🚀 Şu an geliştirdiklerim · İLGE AI

<p><picture><source media="(max-width: 767px)" srcset="assets/tr/now-mobile.svg"><img src="assets/tr/now.svg" width="100%" alt="GOZLE, filo yönetimi, ILGE-DESK ve ILGE-HUB"></picture></p>

- **GOZLE:** Operatör, kod değişmeden reçeteyi düzenler ve kamera görüntüsü üzerinde kontrol bölgelerini çizer
- **Filo yönetimi:** Uzak masaüstü, dosya aktarımı, yazılım güncelleme ve bilgisayarı uzaktan açma; yapılan işlemler kayıt altında
- **ILGE-DESK:** Şirketin kendi özel ağı üzerinden ekran, pano ve dosya paylaşımı
- **ILGE-HUB:** Kaynak kodu şirket içinde tutan, PostgreSQL tabanlı Git sunucusu

## 🧭 Nasıl çalışıyorum

<p><picture><source media="(max-width: 767px)" srcset="assets/tr/flow-mobile.svg"><img src="assets/tr/flow.svg" width="100%" alt="Görüntü alma, AI servisi, logic servisi, operatör ekranı"></picture></p>

- **Bozmadan değiştiririm:** Yaklaşık 4.000 satırlık tek parça bir görü uygulamasını üç servise böldüm, sonuçların aynı kaldığını kayıtlı videolarla kanıtladım. Bu test her build'de çalışıyor
- **Fabrika sahasına göre kurarım:** Sistemler internetsiz kurulur, tek komutla güncellenir, saniyeler içinde önceki sürüme döner
- **Tekrarlanabilir sürüm çıkarırım:** Tek bir Git etiketi, masaüstü uygulamasını Linux, Windows ve macOS için test edip paketler. Bu hattı başka projelerin de kullanabileceği bir araca dönüştürdüm
- **Ortak standart kurarım:** Şirket projeleri için Docker standardı yazdım: çalışan şablon, otomatik yapı kontrolü, rehberler ve eğitim sunumu
- **Test yazarım:** Uzak masaüstü, filo yönetimi ve denetim ürünlerinde toplam 700+ otomatik test

## 🎥 Video hatları: DeepStream ve GStreamer

<p><picture><source media="(max-width: 767px)" srcset="assets/tr/pipeline-mobile.svg"><img src="assets/tr/pipeline.svg" width="100%" alt="DeepStream: kaynak, çözme, toplama, çıkarım, takip, çıktı"></picture></p>

DeepStream ve GStreamer'ı en yoğun kullandığım, AISOFT ekibiyle geliştirdiğimiz iki büyük proje:

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/tr/tofas.svg" alt="TOFAŞ işçi aktivitesi"><br>
      <b>🚗 TOFAŞ · Otomotiv üretim hatları</b><br>
      Montaj, kalıp ve süspansiyon hatlarındaki kamera görüntüsünü işçi aktivitesine, operasyona ve iş çevrimine dönüştürüyor.<br><br><b>Hat:</b> RTSP → DeepStream → YOLOv8 poz (TensorRT) → NvDCF takip → GRU aktivite modeli<br><b>Çıktı:</b> Alan ve vardiya bazında 30 dakikalık raporlar, OCR ile okunan kalıp numaraları
    </td>
    <td width="50%" valign="top">
      <img src="assets/tr/ugurlu.svg" alt="Uğurlu makine ve robot durumu"><br>
      <b>🏭 Uğurlu Oto Cam · Üretim izleme (MES)</b><br>
      Cam makinelerini ve robotları izliyor, duruşları ve anormal durumları buluyor, robot çevrim sürelerini ölçüp fabrikanın MES ekranlarına aktarıyor.<br><br><b>Hat:</b> RTSP → GStreamer → DeepStream → YOLOv8 (TensorRT) → takip → kural motoru<br><b>Süreklilik:</b> Bağlantısı kopan kamera kendiliğinden yeniden bağlanıyor, diğerleri çalışmaya devam ediyor
    </td>
  </tr>
</table>

- **Kurulum:** TOFAŞ ve liman iş güvenliği projelerinin DeepStream 6.3 ve CUDA içeren Docker ortamlarını kurdum
- **DeepStream 9 ve MCP:** Yeni sürümleri takip ediyorum. NVIDIA'nın Inference Builder MCP sunucusuyla yapay zeka asistanı üzerinden video hattı üretiyorum; 6.3'teki bir hattı 9'a taşıma çalışması ve aynı anda 30 adet 1080p yayın işleyen bir demo yaptım
- **TensorRT:** YOLOv8 tespit ve poz modelleri FP16 motoruyla çalışır; toplu işleme ve özel çıktı ayrıştırma `nvinfer` üzerinden ayarlanır
- **GStreamer:** ILGE-DESK, Wayland ekranını `pipewiresrc` ile yakalar ve yalnızca biri bağlıyken çalıştırır
- **Sorun giderme:** Boxify, Linux'taki GStreamer ve GLib sürüm çakışmasını açılışta bulup düzeltir

## 🏭 Önceki işim · AISOFT

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/ccr.jpg" alt="Cam kırılma analizi (CCR)"><br>
      <b>🔍 Cam kırılma analizi (CCR)</b><br>
      Tepe kamerası ve yüksek çözünürlüklü el kamerasıyla otomatik ECE R-43 testi. U-Net modeli test alanındaki parçaları ayırıp sayıyor. Test süresi: 15 dk → <b>1,38 dk</b>. İki cam üreticisinde çalışıyor.
    </td>
    <td width="50%" valign="top">
      <img src="assets/tr/bottling.svg" alt="Su dolum hattı denetimi"><br>
      <b>💧 Su dolum hattı denetimi</b><br>
      Her şişede kapak var mı, kalkık mı, kusurlu mu, rengi doğru mu ve su seviyesi yeterli mi kontrol ediyor. NVIDIA Jetson üzerinde TensorRT ile çalışıyor, hatalı şişeyi PLC ile hattan ayırıyor. Kapak ve dolum hatalarında <b>%97,9</b> doğruluk.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/2dcheck.jpg" alt="TÜBİTAK 1711 (2dCheck)"><br>
      <b>📐 TÜBİTAK 1711 (2dCheck)</b><br>
      Camdaki çizik ve kusurları buluyor, CAD (DXF) çizimine hizalayıp sub-pixel kenar tespitiyle ölçüyor. Endüstriyel kamera ve PLC kontrollü konveyörle çalışıyor.
    </td>
    <td width="50%" valign="top">
      <img src="assets/assembly.svg" alt="Montaj hattı analizi"><br>
      <b>🦾 Montaj hattı analizi</b><br>
      NVIDIA DeepStream ile çok kameradan gelen tespit ve poz verisini işçi aktivitesine, operasyona ve iş çevrimine dönüştürüyor. 2 kişilik ekiple geliştirildi, başka üretim hatlarına da uyarlandı.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/thermal.jpg" alt="Termal izleme"><br>
      <b>🔥 Termal izleme</b><br>
      Hareketli termal kameralar kömür sahasını belirli rotalarda tarıyor. Sistem her ölçümü kameranın gerçek açısıyla eşleştirip ısı anomalilerini operatöre erkenden bildiriyor.
    </td>
    <td width="50%" valign="top">
      <img src="assets/tr/monitoring.svg" alt="Merkezi izleme"><br>
      <b>📡 Merkezi izleme</b><br>
      Sahadaki sistemlerin CPU, GPU, disk, log ve Docker konteynerlerini izliyor. Yeni hataları buluyor, tekrarları eliyor ve hata ayrıntısıyla e-posta gönderiyor.
    </td>
  </tr>
</table>

🚢 **Ayrıca: liman iş güvenliği.** Çok kameradan baretsiz çalışanları tespit edip olaylara dönüştüren sistem. Veritabanı, API, web ve kural servislerinin Docker ortamını kurdum.

<sub>İş kodlarım gizli. Dolum, montaj, izleme, nesne takibi ve zaman çizelgesi görselleri çizimdir. Daha fazlası <a href="https://mtalhayayla.github.io/">portfolyomda</a>.</sub>

## ✍️ Yazılar

Görüntü işleme sistemleri üzerine notlar. Her yazının arkasında bir deney ya da ölçüm var; hepsi Türkçe ve İngilizce.

- [Makine görüsünde aydınlatma: Şeffaf ambalajdaki yansımayı ışıkla çözmek](https://mtalhayayla.github.io/articles/transparent-packaging-glare.html)
- [Kamera kalibrasyonunda RMS yanılgısı: Düşük hata neden doğru ölçüm demek değil?](https://mtalhayayla.github.io/articles/camera-calibration-rms.html)
- [GPU kapasite hesabı: Bir ekran kartı kaç canlı kamera taşır?](https://mtalhayayla.github.io/articles/gpu-capacity-latency.html)
- [DeepStream'de RTSP kamera kopması: Yeniden bağlanma ve doğru zaman aşımı](https://mtalhayayla.github.io/articles/deepstream-rtsp-reconnect.html)
- [Video veri setinde sızıntı: Kareleri rastgele bölmek doğruluğu neden şişirir?](https://mtalhayayla.github.io/articles/video-data-leakage.html)
- [Video analitiğinde yanlış alarm: Kare tespitinden güvenilir olaya](https://mtalhayayla.github.io/articles/detection-to-event.html)
- [YOLO kutusu neden kayık çıkar? Letterbox ve koordinat dönüşümü](https://mtalhayayla.github.io/articles/letterbox-coordinates.html)
- [Alt piksel kenar tespiti: Ölçümde Canny neden yetmez?](https://mtalhayayla.github.io/articles/subpixel-edge-measurement.html)

**[22 yazının tamamı →](https://mtalhayayla.github.io/articles.html)**

**Adım adım rehberler**

- [**SchoolStream**: Sıfırdan DeepStream, sekiz derslik seri](https://mtalhayayla.github.io/guides/schoolstream-1-camera-to-event.html)
- [Kamera ağı kurarken IP ve alt ağ hesabı](https://mtalhayayla.github.io/guides/camera-network-subnet.html)
- [GStreamer'a giriş: Sekiz komutla boru hattı mantığı](https://mtalhayayla.github.io/guides/gstreamer-first-steps.html)
- [YOLO veri setini eğitimden önce kontrol etmek: Yedi hata, bir betik](https://mtalhayayla.github.io/guides/check-yolo-dataset.html)

[15 rehberin tamamı →](https://mtalhayayla.github.io/guides.html)

## 📦 Açık kaynak

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/mtalhaYAYLA/Boxify"><img src="assets/boxify.jpg" alt="Boxify"></a>
      <br><br>
      <img src="assets/tr/tracking.svg" alt="Nesne takibi">
    </td>
    <td width="50%" valign="top">
      <h3>🦉 <a href="https://github.com/mtalhaYAYLA/Boxify">Boxify</a></h3>
      Nesne tespitinin bütün adımları için Linux, Windows ve macOS'ta çalışan masaüstü uygulaması.
      <ul>
        <li><b>Bir kez çiz:</b> SAM 2 veya SAM 3 nesneyi dönse de önü kapansa da izler, emin olmadığı kareleri işaretler</li>
        <li><b>Yazıyla etiketle:</b> "forklift, baret" yaz, YOLO-World veya YOLOE bulsun</li>
        <li><b>Önce denetle:</b> Bozuk etiketi ve eğitim/doğrulama sızıntısını eğitim başlamadan bulur</li>
        <li><b>Karşılaştır:</b> Modelleri aynı veride ölçer, nerede yanıldıklarını gösterir, MLflow'a kaydeder</li>
        <li><b>Canlı görüntü:</b> USB, RTSP ve Hikrobot endüstriyel kameralar</li>
      </ul>
      🦺 <a href="https://github.com/mtalhaYAYLA/Industrial-Safety-Vision"><b>Industrial-Safety-Vision</b></a><br>
      YOLO ve PyQt ile baret ve yelek kontrolü (ilk örnek)
    </td>
  </tr>
</table>

## 🛠️ Teknolojiler

<p align="center">
  <img src="https://skillicons.dev/icons?i=python,c,cpp,bash,pytorch,tensorflow,opencv,fastapi,qt,docker,postgres,linux,raspberrypi,git&perline=7" alt="Python, C, C++, Bash, PyTorch, TensorFlow, OpenCV, FastAPI, Qt, Docker, PostgreSQL, Linux, Raspberry Pi, Git">
</p>
<p align="center">
  <img src="https://img.shields.io/badge/YOLO-111F68?style=flat-square&logo=ultralytics&logoColor=white" alt="YOLO">
  <img src="https://img.shields.io/badge/DeepStream-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="DeepStream">
  <img src="https://img.shields.io/badge/GStreamer-CF2E2E?style=flat-square" alt="GStreamer">
  <img src="https://img.shields.io/badge/TensorRT-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="TensorRT">
  <img src="https://img.shields.io/badge/Jetson-76B900?style=flat-square&logo=nvidia&logoColor=white" alt="Jetson">
  <img src="https://img.shields.io/badge/PLC%20%C2%B7%20Modbus%20TCP-555555?style=flat-square" alt="PLC and Modbus TCP">
  <img src="https://img.shields.io/badge/ESP32-E7352C?style=flat-square&logo=espressif&logoColor=white" alt="ESP32">
</p>

## 🎓 42 School

42 ortak çekirdeğini (common core) %100 tamamladım (Ekim 2022 – Şubat 2025). ⭐ işaretli projeler bonus bölümüyle geçti.

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/minishell.jpg" alt="MiniShell">
    </td>
    <td width="50%" valign="top">
      <h3>🐚 MiniShell</h3>
      C ile ekip olarak yazdığımız Bash benzeri kabuk: pipe, yönlendirme, heredoc, ortam değişkenleri, sinyaller ve çıkış kodları.<br><br><sub>Ekran görüntüsü programın gerçek çıktısıdır.</sub>
    </td>
  </tr>
</table>

| | Proje | Konu | |
|:-:|:--|:--|:-:|
| 📚 | [**Libft**](https://github.com/mtalhaYAYLA/42Cursus-Libft) ⭐ | Kendi C kütüphanem | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 📄 | [**Get Next Line**](https://github.com/mtalhaYAYLA/42Cursus-Get_Next_Line) ⭐ | Dosyayı satır satır okuma | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🖨️ | [**ft_printf**](https://github.com/mtalhaYAYLA/42Cursus-ft_Printf) | <code>printf</code> fonksiyonunun yeniden yazımı | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 📡 | [**minitalk**](https://github.com/mtalhaYAYLA/42Cursus-miniTalk) | Unix sinyalleriyle süreçler arası mesajlaşma | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🎮 | [**so_long**](https://github.com/mtalhaYAYLA/42Cursus-So_Long) ⭐ | Küçük bir 2D oyun | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🔀 | [**push_swap**](https://github.com/mtalhaYAYLA/42Cursus-Push_Swap) ⭐ | İki yığınla, az hamlede sıralama | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🍝 | [**Philosophers**](https://github.com/mtalhaYAYLA/42Cursus-Philosophers) ⭐ | Thread ve mutex kullanımı | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🕹️ | **cub3D** ⭐ | Raycasting ile 3D labirent oyunu | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🌐 | [**NetPractice**](https://github.com/mtalhaYAYLA/42Cursus-NetPractice) | IP adresleme ve alt ağlar | ![TCP/IP](https://img.shields.io/badge/TCP%2FIP-555555?style=flat-square&logoColor=white) |
| 🧱 | [**C++ Modules**](https://github.com/mtalhaYAYLA/42Cursus-CPP_Modules) | Nesne yönelimli programlama | ![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white) |
| 💬 | **ft_irc** ⭐ | Standart istemcilerle çalışan, C++98 ile yazılmış IRC sunucusu | ![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white) |
| 🐳 | [**Inception**](https://github.com/mtalhaYAYLA/42Cursus-Inception) | Çok konteynerli altyapı | ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) |

## 📬 İletişim

Makine görüsü, uç cihazda çalıştırma ve zor fabrika problemleri üzerine konuşmayı severim.

<p align="center">
  <a href="https://mtalhayayla.github.io/"><img src="https://img.shields.io/badge/Portfolio-100028?style=for-the-badge" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/muhammed-talha-yayla/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn"></a>
  <a href="mailto:talha.muhammed.yayla@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>
