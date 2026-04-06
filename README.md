# 🚗 Drowsiness Detection System (DDS)

A real-time computer vision-based system that detects driver drowsiness using facial landmarks, eye-blink patterns, and head pose estimation. The system alerts the user instantly through an alarm and provides a modern UI for monitoring.

---

## 📌 Overview

Driver fatigue is one of the leading causes of road accidents. This project aims to enhance safety by continuously monitoring the driver's state and triggering alerts when signs of drowsiness are detected.

---

## ✨ Features

* 👁️ Real-time eye blink detection
* 😴 Drowsiness and sleep detection
* 🧠 Head tilt detection
* 🔊 Smart alarm system (auto start/stop)
* 🖥️ Modern dark UI (CustomTkinter)
* 🎥 Live camera feed
* ⚡ Lightweight and fast execution

---

## 🛠️ Tech Stack

* **Language:** Python
* **Libraries:** OpenCV, Dlib, Imutils
* **UI Framework:** CustomTkinter
* **Image Processing:** Pillow
* **Audio:** Pygame

---

## 🧠 How It Works

1. Face is detected using Dlib’s frontal face detector
2. Facial landmarks (68 points) are extracted
3. Eye blink ratio is calculated
4. Head tilt is analyzed
5. System classifies user state:

   * **ACTIVE**
   * **DROWSY**
   * **SLEEPING**
6. Alarm is triggered for unsafe states

---

## 📸 Demo

*Add your screenshot here*

```md
![Demo](demo.png)
```

---

## 🚀 Installation & Setup

### 1. Clone Repository

```bash
git clone https://github.com/charlie00769/Drowsiness-Detection-System.git
cd Drowsiness-Detection-System
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Download Required Model

Download from:
https://github.com/davisking/dlib-models

File:

```
shape_predictor_68_face_landmarks.dat
```

Place it in the project root directory.

---

### 4. Run Application

```bash
python ui_main.py
```

---

## 📂 Project Structure

```
DDS/
│
├── ui_main.py
├── config.py
├── detector_eye_blink.py
├── detector_head_pose.py
├── utils_alarm.py
├── alert.mp3
├── requirements.txt
├── TESTING.md
└── README.md
```

---

## ⚙️ Configuration

Modify `config.py` to adjust:

* Detection thresholds
* Alarm sensitivity
* File paths

---

## 🧪 Testing

### Black Box Testing

The system was tested under various real-world conditions:

* Active state → no alarm
* Drowsy state → alarm triggered
* Sleeping state → continuous alarm
* Head tilt detection
* Alarm toggle functionality
* No face detection handling

All test cases passed successfully.

---

### White Box Testing

Internal logic verification included:

* Blink detection conditions
* State transitions (Active, Drowsy, Sleeping)
* Alarm start/stop control
* Head tilt condition handling

---

## 🎯 Use Cases

* Driver safety systems
* Smart vehicles
* Fatigue monitoring
* Academic and research projects

---

## ⚠️ Limitations

* Requires proper lighting conditions
* Accuracy depends on camera quality
* Not suitable for extreme head angles

---

## 🔮 Future Improvements

* 📊 Blink rate analytics dashboard
* 📱 Mobile integration
* 🧠 AI-based fatigue prediction
* 🌐 Cloud-based monitoring
* 🎨 Enhanced UI/UX

---

## 🤝 Contribution

Contributions are welcome. Fork the repository and submit a pull request.

---

## 📜 License

This project is intended for educational purposes.

---

## 👨‍💻 Author

**Charlie (charlie00769)**
GitHub: https://github.com/charlie00769

---

## ⭐ Support

If you found this project useful, consider giving it a star ⭐
