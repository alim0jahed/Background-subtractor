# Background Subtraction 
A simple project that performs `background subtraction` in real time using a *webcam* and *OpenCV's MOG2*
to detect moving foreground objects by seperating them from the static background.

---
## 🔧Features
- Live video capture using your webcam
- Foregground extraction using MOG2
- Real-time display of :
  - Original video stream
  - Foreground mask (moving objects)

---
## 📦Requirements
1. python 3.8+
2. Opencv

- Note : you can also see Requirements for this project in `Requirements.txt` file

---
## ▶️ How to run
1. Clone or download this repository.
2. Run `main.py`.
3. Press `esc` to close the program.

---
## ⚙️How it works

The `MOG2` algorithm models each pixel as mixture of Gaussians and uses statistical methods to calssify 
pixels as either background or foreground. It adapts over time, making it ideal for real-time tracking.
