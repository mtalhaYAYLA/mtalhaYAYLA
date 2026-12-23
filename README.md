<p align="center">
  <img src="https://user-images.githubusercontent.com/58959408/232639433-cb0aea21-66f0-4508-a771-85e2089c5a87.gif" width="100%" alt="Pixel art developer at a desk">
</p>

<p align="right"><b>English</b> · <a href="README_TR.md">Türkçe</a></p>

<h1 align="center">Hi 👋, I'm Muhammed Talha Yayla</h1>
<h3 align="center">AI & Computer Vision Engineer · Industrial AI</h3>

<p align="center">
  <a href="https://mtalhayayla.github.io/"><img src="https://img.shields.io/badge/Portfolio-100028?style=for-the-badge" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/muhammed-talha-yayla/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn"></a>
  <a href="mailto:talha.muhammed.yayla@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>

I take computer vision from the first camera test to a running production line. I currently build visual inspection and process control systems at **İLGE AI** in Turkey. Before that, I shipped factory systems at **AISOFT**.

<p><picture><source media="(max-width: 767px)" srcset="assets/en/impact-mobile.svg"><img src="assets/en/impact.svg" width="100%" alt="Results: glass test 15 to 1.38 minutes, 97.9% cap and fill defect accuracy, 45,000 bottles per hour design speed, 700+ automated tests"></picture></p>

## 🚀 What I'm building now · İLGE AI

<p><picture><source media="(max-width: 767px)" srcset="assets/en/now-mobile.svg"><img src="assets/en/now.svg" width="100%" alt="GOZLE, fleet management, ILGE-DESK and ILGE-HUB"></picture></p>

- **GOZLE:** operators edit recipes and draw inspection zones on the camera image, with no code changes
- **Fleet management:** remote desktop, file transfer, software updates and remote power-on, with an audit log
- **ILGE-DESK:** screen, clipboard and file sharing on the company's own private network
- **ILGE-HUB:** Git hosting with PostgreSQL that keeps source code inside the company

## 🧭 How I build

<p><picture><source media="(max-width: 767px)" srcset="assets/en/flow-mobile.svg"><img src="assets/en/flow.svg" width="100%" alt="Capture, AI service, logic service, operator screen"></picture></p>

- **Change without breaking:** I split a ~4,000-line vision app into three services, then used recorded videos to prove that the results stayed identical. That test runs in every build
- **Made for the factory floor:** systems install without internet, update with one command and roll back in seconds
- **Repeatable releases:** one Git tag tests, builds and packages the desktop app for Linux, Windows and macOS. I turned that pipeline into a tool other projects can reuse
- **Shared standard:** I wrote a Docker standard for company projects, with a working template, automatic structure checks, guides and training slides
- **Tested:** 700+ automated tests across the remote desktop, fleet management and inspection products

## 🎥 Video pipelines: DeepStream & GStreamer

<p><picture><source media="(max-width: 767px)" srcset="assets/en/pipeline-mobile.svg"><img src="assets/en/pipeline.svg" width="100%" alt="DeepStream: source, decode, batch, infer, track, output"></picture></p>

The two large projects where I used DeepStream and GStreamer the most, built with the AISOFT team:

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/en/tofas.svg" alt="TOFAŞ worker activity"><br>
      <b>🚗 TOFAŞ · Automotive production lines</b><br>
      Turns camera streams from the assembly, die and suspension lines into worker activity, operations and work cycles.<br><br><b>Pipeline:</b> RTSP → DeepStream → YOLOv8 pose (TensorRT) → NvDCF tracking → GRU activity model<br><b>Output:</b> 30 minute reports by area and shift, die numbers read with OCR
    </td>
    <td width="50%" valign="top">
      <img src="assets/en/ugurlu.svg" alt="Uğurlu machine and robot status"><br>
      <b>🏭 Uğurlu Oto Cam · Production monitoring</b><br>
      Watches glass machines and robots, detects stops and abnormal states, and measures robot cycle times for the factory's MES screens.<br><br><b>Pipeline:</b> RTSP → GStreamer → DeepStream → YOLOv8 (TensorRT) → tracking → rules<br><b>Reliability:</b> a camera that drops is reconnected on its own while the others keep running
    </td>
  </tr>
</table>

- **Deployment:** I set up the DeepStream 6.3 and CUDA Docker environments for the TOFAŞ and port safety projects
- **DeepStream 9 & MCP:** I keep up with new releases. I use NVIDIA's Inference Builder MCP server to generate pipelines from an AI coding assistant, have been porting a 6.3 pipeline to 9, and built a demo with 30 simultaneous 1080p streams
- **TensorRT:** YOLOv8 detection and pose models run as FP16 engines, with batching and custom output parsing configured in `nvinfer`
- **GStreamer:** ILGE-DESK captures Wayland screens with `pipewiresrc`, and starts capturing only while someone is connected
- **Troubleshooting:** Boxify detects and fixes GStreamer and GLib version conflicts on Linux at startup

## 🏭 Previously · AISOFT

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/ccr.jpg" alt="Glass fragmentation (CCR)"><br>
      <b>🔍 Glass fragmentation (CCR)</b><br>
      Automated ECE R-43 testing with an overhead camera and a high-resolution handheld camera. A U-Net model segments and counts the fragments in the test area. Test time: 15 min → <b>1.38 min</b>. Runs at two glass manufacturers.
    </td>
    <td width="50%" valign="top">
      <img src="assets/en/bottling.svg" alt="Bottling line inspection"><br>
      <b>💧 Bottling line inspection</b><br>
      Checks every bottle for a missing, lifted or damaged cap, the wrong cap color and the water level. Runs with TensorRT on NVIDIA Jetson and rejects faulty bottles through the PLC. <b>97.9%</b> accuracy on cap and fill defects.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/2dcheck.jpg" alt="TÜBİTAK 1711 (2dCheck)"><br>
      <b>📐 TÜBİTAK 1711 (2dCheck)</b><br>
      Finds scratches and defects on glass, and measures it with sub-pixel edge detection aligned to CAD (DXF) drawings. Industrial camera with a PLC-controlled conveyor.
    </td>
    <td width="50%" valign="top">
      <img src="assets/assembly.svg" alt="Assembly line analysis"><br>
      <b>🦾 Assembly line analysis</b><br>
      Turns multi-camera detection and pose data into worker activities, operations and work cycles, with NVIDIA DeepStream. Built in a team of two, then adapted to other production lines.
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/thermal.jpg" alt="Thermal monitoring"><br>
      <b>🔥 Thermal monitoring</b><br>
      Pan-tilt thermal cameras scan coal stockyards along set routes. The system links each reading to a real camera angle and warns operators about heat anomalies early.
    </td>
    <td width="50%" valign="top">
      <img src="assets/en/monitoring.svg" alt="Central monitoring"><br>
      <b>📡 Central monitoring</b><br>
      Watches CPU, GPU, disk, logs and Docker containers on deployed systems. Finds new errors, filters repeats and emails a report with the full error trace.
    </td>
  </tr>
</table>

🚢 **Also: port safety.** Multi-camera hard hat detection that groups detections into events. I set up the Docker environment for its database, API, web and rule services.

<sub>Work code is private. The bottling, assembly, monitoring, tracking and timeline images are illustrations. More on my <a href="https://mtalhayayla.github.io/">portfolio</a>.</sub>

## ✍️ Articles

Notes on computer vision systems, each with an experiment or a measurement behind it. Every article is in English and Turkish.

- [Machine vision lighting: fixing glare on transparent packaging with light, not software](https://mtalhayayla.github.io/articles/transparent-packaging-glare.html)
- [Camera calibration and the RMS trap: why a low error does not mean accurate measurement](https://mtalhayayla.github.io/articles/camera-calibration-rms.html)
- [GPU capacity planning: how many live cameras can one card carry?](https://mtalhayayla.github.io/articles/gpu-capacity-latency.html)
- [RTSP camera dropouts in DeepStream: reconnection and the right timeout](https://mtalhayayla.github.io/articles/deepstream-rtsp-reconnect.html)
- [Data leakage in video datasets: why random frame splits inflate accuracy](https://mtalhayayla.github.io/articles/video-data-leakage.html)
- [False alarms in video analytics: from frame detections to reliable events](https://mtalhayayla.github.io/articles/detection-to-event.html)
- [Why do YOLO boxes land in the wrong place? Letterbox and coordinate transforms](https://mtalhayayla.github.io/articles/letterbox-coordinates.html)
- [Sub-pixel edge detection: why is Canny not enough for measurement?](https://mtalhayayla.github.io/articles/subpixel-edge-measurement.html)

**[All 22 articles →](https://mtalhayayla.github.io/articles.html)**

**Step-by-step guides**

- [**SchoolStream**: DeepStream from zero, an eight-lesson series](https://mtalhayayla.github.io/guides/schoolstream-1-camera-to-event.html)
- [IP and subnet maths for a camera network](https://mtalhayayla.github.io/guides/camera-network-subnet.html)
- [Getting started with GStreamer: how pipelines think, in eight commands](https://mtalhayayla.github.io/guides/gstreamer-first-steps.html)
- [Checking a YOLO dataset before training: seven mistakes, one script](https://mtalhayayla.github.io/guides/check-yolo-dataset.html)

[All 15 guides →](https://mtalhayayla.github.io/guides.html)

## 📦 Open source

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/mtalhaYAYLA/Boxify"><img src="assets/boxify.jpg" alt="Boxify"></a>
      <br><br>
      <img src="assets/en/tracking.svg" alt="Object tracking">
    </td>
    <td width="50%" valign="top">
      <h3>🦉 <a href="https://github.com/mtalhaYAYLA/Boxify">Boxify</a></h3>
      Desktop app for the whole object detection workflow, on Linux, Windows and macOS.
      <ul>
        <li><b>Draw once:</b> SAM 2 or SAM 3 follows the object through rotation and occlusion, and flags uncertain frames</li>
        <li><b>Label by text:</b> type "forklift, helmet" and YOLO-World or YOLOE finds them</li>
        <li><b>Check first:</b> finds broken labels and train/validation leaks before training starts</li>
        <li><b>Compare:</b> tests models on the same data, shows where they fail and logs to MLflow</li>
        <li><b>Live input:</b> USB, RTSP and Hikrobot industrial cameras</li>
      </ul>
      🦺 <a href="https://github.com/mtalhaYAYLA/Industrial-Safety-Vision"><b>Industrial-Safety-Vision</b></a><br>
      Helmet and vest checks with YOLO and PyQt (proof of concept)
    </td>
  </tr>
</table>

## 🛠️ Tech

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

I completed 100% of the 42 common core (October 2022 – February 2025). ⭐ marks projects passed with the bonus part.

<table>
  <tr>
    <td width="50%" valign="top">
      <img src="assets/minishell.jpg" alt="MiniShell">
    </td>
    <td width="50%" valign="top">
      <h3>🐚 MiniShell</h3>
      A Bash-like shell written in C as a team project: pipes, redirections, heredoc, environment variables, signals and exit codes.<br><br><sub>The screenshot is real output from the program.</sub>
    </td>
  </tr>
</table>

| | Project | Topic | |
|:-:|:--|:--|:-:|
| 📚 | [**Libft**](https://github.com/mtalhaYAYLA/42Cursus-Libft) ⭐ | My own C library | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 📄 | [**Get Next Line**](https://github.com/mtalhaYAYLA/42Cursus-Get_Next_Line) ⭐ | Reading a file descriptor line by line | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🖨️ | [**ft_printf**](https://github.com/mtalhaYAYLA/42Cursus-ft_Printf) | Reimplementation of <code>printf</code> | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 📡 | [**minitalk**](https://github.com/mtalhaYAYLA/42Cursus-miniTalk) | Messaging between processes with Unix signals | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🎮 | [**so_long**](https://github.com/mtalhaYAYLA/42Cursus-So_Long) ⭐ | Small 2D game | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🔀 | [**push_swap**](https://github.com/mtalhaYAYLA/42Cursus-Push_Swap) ⭐ | Sorting with two stacks and few moves | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🍝 | [**Philosophers**](https://github.com/mtalhaYAYLA/42Cursus-Philosophers) ⭐ | Threads and mutexes | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🕹️ | **cub3D** ⭐ | 3D maze game with raycasting | ![C](https://img.shields.io/badge/C-00599C?style=flat-square&logo=c&logoColor=white) |
| 🌐 | [**NetPractice**](https://github.com/mtalhaYAYLA/42Cursus-NetPractice) | IP addressing and subnets | ![TCP/IP](https://img.shields.io/badge/TCP%2FIP-555555?style=flat-square&logoColor=white) |
| 🧱 | [**C++ Modules**](https://github.com/mtalhaYAYLA/42Cursus-CPP_Modules) | Object-oriented programming | ![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white) |
| 💬 | **ft_irc** ⭐ | IRC server in C++98 that works with standard clients | ![C++](https://img.shields.io/badge/C++-00599C?style=flat-square&logo=cplusplus&logoColor=white) |
| 🐳 | [**Inception**](https://github.com/mtalhaYAYLA/42Cursus-Inception) | Multi-container infrastructure | ![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white) |

## 📬 Contact

I like talking about machine vision, edge deployment and hard factory problems.

<p align="center">
  <a href="https://mtalhayayla.github.io/"><img src="https://img.shields.io/badge/Portfolio-100028?style=for-the-badge" alt="Portfolio"></a>
  <a href="https://www.linkedin.com/in/muhammed-talha-yayla/"><img src="https://img.shields.io/badge/LinkedIn-0A66C2?style=for-the-badge" alt="LinkedIn"></a>
  <a href="mailto:talha.muhammed.yayla@gmail.com"><img src="https://img.shields.io/badge/Email-EA4335?style=for-the-badge&logo=gmail&logoColor=white" alt="Email"></a>
</p>
