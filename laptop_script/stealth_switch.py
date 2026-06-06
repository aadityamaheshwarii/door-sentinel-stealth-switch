import time
import requests
import pyautogui

ESP32_IP = "http://192.168.4.1"
POLL_INTERVAL = 0.1             
SWITCH_COOLDOWN = 10.0          

print("Stealth Background Monitor Active... Target Node:", ESP32_IP)

while True:
    try:
        response = requests.get(f"{ESP32_IP}/status", timeout=0.5)
        server_status = response.text.strip()
        
        if server_status == "TRIGGER":
            print("\n⚠️ [INTRUDER DETECTED] Switching to educational video instantly!")
            pyautogui.hotkey('ctrl', 'tab') 
            print(f"🔒 Locking screen on educational tab for {SWITCH_COOLDOWN} seconds...")
            time.sleep(SWITCH_COOLDOWN) 
            print("🔓 Cooldown over. Resuming door monitoring.\n")
            
    except requests.exceptions.RequestException:
        pass
        
    time.sleep(POLL_INTERVAL)