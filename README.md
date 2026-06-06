# 🚪 Door Sentinel: Stealth Screen Switcher

An automated hardware-to-software utility that instantly switches your laptop screen from entertainment to an educational environment the exact second someone enters your room. 

This project demonstrates **embedded systems programming (ESP32)**, **local network hosting (Access Point mode)**, and **OS-level UI automation (Python)**.

## 🚀 How It Works
1. The **ESP32** hosts its own standalone Wi-Fi hotspot and monitors a **PIR Motion Sensor**.
2. A background **Python script** on the laptop connects to the ESP32 network and polls a local HTTP endpoint (`192.168.4.1/status`) every 100ms.
3. When motion is detected, the ESP32 triggers the Python script, which simulates OS keyboard shortcuts (`Ctrl + Tab`) using `pyautogui` to swap browser tabs instantly.
4. The script enforces a 10-second lockdown to hold the educational screen in place securely.

## 🛠️ Hardware Requirements
- ESP32 Development Board
- HC-SR501 PIR Motion Sensor
- Jumper Wires

## 🔧 Installation & Setup

### 1. ESP32 Flash
- Open `esp32_firmware/esp32_firmware.ino` in your Arduino IDE.
- Connect your PIR sensor output to **GPIO 13** and flash the board.

### 2. Laptop Configuration
- Connect your laptop's Wi-Fi network directly to the **Door_Sentinel_Net** hotspot.
- Navigate to the `laptop_script` directory and install the dependencies:
  ```bash
  pip install pyautogui requests