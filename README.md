# 🔐 Project CID (Arduino + Python Security Alarm)

**Project CID** is a simple security / intrusion-detection project built with **Arduino + Python**.  
Arduino detects an event (e.g., light/laser interruption using an LDR sensor) and sends a status via **Serial**, while Python listens on the PC and can **play an alert sound**.

---

## ✨ Key Features
- 🚨 Intrusion detection using a sensor input (commonly **LDR + laser** setup)
- 🧠 Arduino sends status text over Serial (e.g., `SAFE` / `THIEF`)
- 💻 Python reads Serial data and triggers **sound alert**
- 📸 Includes project photo
- 🎥 Includes demo video

---

## 🧰 Components (Typical Setup)
- 🟦 Arduino UNO / Nano
- 🔦 Laser module (optional but commonly used)
- 🌗 LDR (Light Dependent Resistor)
- 🔩 Resistors (e.g., 10kΩ for LDR divider, 220Ω if needed)
- 🍞 Breadboard + jumper wires
- 🔊 (Optional) Buzzer / external alarm

---

## 🖼️ Project Photo
![Project Photo](CID.jpg)

---

## 🎥 Demo Video
▶️ **Watch the demo here:** [CID.MOV](CID.MOV)

---

## 📁 Repository Files
- `Project CID.ino` → Arduino code (sensor reading + Serial output)
- `CID.py` → Python script (reads Serial and plays sound)
- `Pakar Sale Ko.wav` → Alert sound file
- `CID.jpg` → Project photo
- `CID.MOV` → Demo video

---

## 🚀 How It Works (Concept)
1. Arduino continuously reads the sensor value (LDR / input pin).
2. Based on a threshold/condition, Arduino prints a message to Serial (example: `THIEF` or `SAFE`).
3. Python listens to the COM port and triggers an alert (sound) when a specific message is received.

---

## 🧑‍💻 Run Instructions

### 1) Upload Arduino Code
1. Open **Arduino IDE**
2. Open: `Project CID.ino`
3. Select:
   - **Tools → Board →** (Uno/Nano)
   - **Tools → Port →** (COM port)
4. Click **Upload** ⬆️

### 2) Run Python Script (PC Side)
1. Install dependency:
   ```bash
   pip install pyserial
---

## Author 👤
Touhidul Islam 🇧🇩  
GitHub: https://github.com/touhidulislam1999

