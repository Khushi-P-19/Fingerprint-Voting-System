# 🔐 Fingerprint Voting System

![Arduino](https://img.shields.io/badge/Arduino-00979C?style=for-the-badge&logo=arduino&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Tkinter](https://img.shields.io/badge/Tkinter-3776AB?style=for-the-badge)

**Secure Biometric Voting System with Fingerprint Authentication & GUI**

---

## 📝 Problem Statement

Traditional voting systems suffer from fake votes, duplicate voting, manual verification delays, and lack of security.  
This project eliminates these issues by using **fingerprint biometrics** for authentication, automatic blacklist management, and a professional GUI for voting and results.

---

## ✨ Solution

A complete two-part system:
- **Arduino** handles fingerprint enrollment and scanning
- **Python** provides a beautiful fullscreen GUI that communicates with Arduino via serial

Voters scan their fingerprint → System verifies ID → Allows single vote → Automatically blacklists repeat attempts → Shows live results with winner declaration.

---

## 🚀 How It Works (Step-by-Step)

1. **Enrollment (One-time)**  
   - Upload `fingerprint.ino` to Arduino  
   - Enroll each voter’s fingerprint (stores template in sensor memory)

2. **Voting Process**  
   - Run `fingerprint voting.py`  
   - Voter enters Name, Age, Gender, Voter ID  
   - Places finger on sensor  
   - Arduino sends matched ID via Serial  
   - Python validates → Opens candidate selection window  
   - Voter selects party → Vote recorded  
   - Duplicate attempt → Added to blacklist

3. **Results**  
   - Click “Show Results” to view vote count, winner, and blacklist

---

## 🛠️ Hardware Requirements

| Component                  | Quantity |
|----------------------------|----------|
| Arduino Uno / Nano         | 1        |
| Adafruit / R307 Fingerprint Sensor | 1 |
| USB Cable                  | 1        |

**Connections**:
- Sensor TX → Arduino Pin 5
- Sensor RX → Arduino Pin 4
- 5V & GND to sensor

---

## 📁 Project Structure
Fingerprint-Voting-System/
├── fingerprint.ino              ← Arduino fingerprint enrollment
├── fingerprint voting.py        ← Main Python voting application
├── images/                      ← Party leader & symbol images
│   ├── modi.jpg
│   ├── bjp.jpg
│   ├── owner_congress.jpg
│   └── ... (6 parties)
└── README.md
