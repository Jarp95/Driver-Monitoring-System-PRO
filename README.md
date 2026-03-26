# 🚗 Driver Monitoring System PRO (ADAS UI)

An advanced real-time driver monitoring system using computer vision and artificial intelligence. It detects fatigue, distraction, and phone usage to enhance driving safety.

---

## 🧠 Features

- 👁️ Drowsiness detection  
  - Eye Aspect Ratio (EAR) analysis  
  - Dynamic eye closure detection  
  - Automatic user calibration  

- 📱 Phone usage detection  
  - Powered by YOLOv8  
  - Position filtering relative to the face  

- 🎯 Distraction detection  
  - Face position tracking  
  - Driver focus evaluation  

- 📊 Metrics system  
  - Real-time attention level calculation  
  - Continuous behavior monitoring  

- 🖥️ ADAS-style interface  
  - Visual indicators for fatigue and distraction  
  - Real-time driver status  
  - Smart vehicle-inspired UI  

---

## 🛠️ Technologies Used

- OpenCV  
- MediaPipe  
- YOLOv8 (Ultralytics)  
- Python  

---

## ⚙️ Installation

1. Clone this repository:
```bash
git clone https://github.com/your-username/driver-monitoring-system.git
cd driver-monitoring-system
```

2. Install dependencies:
```bash
pip install opencv-python mediapipe ultralytics numpy
```

3. Download the YOLOv8 model (if not automatically downloaded):
```bash
yolo detect predict model=yolov8s.pt
```

---

## ▶️ Usage

Run the system with:

```bash
python main.py
```

Press `ESC` to exit.

---

## 🧪 How It Works

The system combines multiple techniques:

- **Face Mesh (MediaPipe):**
  - Detects facial landmarks  
  - Computes EAR to evaluate drowsiness  

- **YOLOv8:**
  - Performs real-time object detection (phone)  

- **Smart logic:**
  - Data smoothing (deque)  
  - EAR derivative (dynamic detection)  
  - Automatic user calibration  

---

## 📈 Status Indicators

- ATENTO 🟢 → Normal driving  
- ALERTA 🔴 → Possible drowsiness  
- CELULAR 🔴 → Phone usage detected  
- DISTRAIDO 🔵 → Driver looking away  

---

## 🚀 Future Improvements

- Real-time sound alerts  
- Mobile app integration  
- Cloud data storage  
- Custom model training  
- Integration with real vehicle systems  

---

## 📸 Demo (optional)

Add a GIF or video showing the system in action:

```markdown
![demo](https://drive.google.com/file/d/17H4Dx0jo-YZg3FVuPVc9A3Psg_nAPcT7/view?usp=sharing)
```

---

## 👨‍💻 Author

Developed by Jason Rodríguez  
Focused on computer vision, robotics, and intelligent systems.

---

## ⭐ Support

If you like this project:

- Give it a ⭐ on GitHub  
- Share it  
- Follow me for more robotics projects 🤖  

---

💡 This project is ideal for applications in vehicle safety, research, and ADAS system development.
