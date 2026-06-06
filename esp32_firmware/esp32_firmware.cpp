#include <WiFi.h>
#include <WebServer.h>

const char* ap_ssid     = "Door_Sentinel_Net";
const char* ap_password = "StealthPassword123"; 

const int PIR_PIN = 13; 
bool motionDetected = false;

WebServer server(80);

void handleStatus() {
    if (motionDetected) {
        server.send(200, "text/plain", "TRIGGER");
        motionDetected = false; 
    } else {
        server.send(200, "text/plain", "SAFE");
    }
}

void setup() {
    Serial.begin(115200);
    pinMode(PIR_PIN, INPUT);

    WiFi.softAP(ap_ssid, ap_password);
    IPAddress IP = WiFi.softAPIP();

    server.on("/status", handleStatus);
    server.begin();
}

void loop() {
    server.handleClient();

    if (digitalRead(PIR_PIN) == HIGH) {
        motionDetected = true;
    }
}