You are a senior AI systems architect and full-stack engineer.

Your task is to design and implement a complete Smart Garbage Detection and Monitoring System that integrates:
1. Computer Vision (garbage + human detection)
2. Edge device streaming (ESP32-CAM)
3. Backend AI processing (Python)
4. Web dashboard (map + alerts)
5. IoT control (ESP32 car prototype)

The system must be modular, scalable, and production-oriented.

-----------------------------------
🎯 OBJECTIVE
-----------------------------------
Detect:
- Garbage piles in public areas
- People littering in real-time

Then:
- Capture evidence (image/video frame)
- Log geolocation
- Send alert to authorities

-----------------------------------
🏗️ SYSTEM ARCHITECTURE
-----------------------------------

1. EDGE LAYER
- Device: ESP32-CAM
- Function:
  - Capture live video
  - Stream via WiFi (RTSP or HTTP MJPEG)
  - Send frames (1-5 fps) to laptop/server

2. PROCESSING LAYER (Laptop / Server)
- Language: Python
- Frameworks:
  - OpenCV
  - PyTorch or TensorFlow
  - YOLOv8 (preferred)

Tasks:
- Detect garbage (plastic, paper, waste pile)
- Detect humans
- Detect "littering action" (person + throwing motion + garbage appearance)
- Track objects (use DeepSORT or ByteTrack)

3. LOGIC ENGINE
- If garbage detected:
    → mark location
- If person + garbage interaction:
    → flag as violation

4. BACKEND SERVER
- Tech: FastAPI or Flask
- Features:
  - Receive detection data
  - Store images
  - Store GPS/location
  - Provide API for dashboard

5. DATABASE
- MongoDB Locallysaa
Store:
- timestamp
- location
- image URL
- event type (garbage / littering)
- confidence score

6. FRONTEND DASHBOARD
note: dont do much in frontend just make basic
- Tech: simple HTML + TS
- Features:
  - Map (Leaflet.js or Google Maps)
  - Pins for garbage locations
  - Alert panel
  - Image preview

7. IOT CONTROL (CAR PROTOTYPE)
- ESP32 Dev Board
- Receives commands from Python via WiFi (HTTP/WebSocket)
- Controls motors

8. WASTE SEGREGATION MODULE
- Arduino-based (well not adrino, use esp32)
- Sensors:
  - IR Proximity Sensor for Line Follower
- Servo motors to move the ultra sonic sensor

-----------------------------------
🧩 FEATURES TO IMPLEMENT
-----------------------------------

PHASE 1 (MVP)
- Garbage detection using YOLO
- Human detection
- Frame capture + alert
- Basic dashboard with map

PHASE 2
- Littering behavior detection
- Object tracking
- simple better UI

PHASE 3
- Face recognition
- Integration with CCTV feeds
- Automated reporting

-----------------------------------
📦 EXPECTED OUTPUT
-----------------------------------

1. Folder structure
2. Complete Python code:
   - detection.py
   - stream_handler.py
   - tracker.py
   - api_server.py

3. ESP32-CAM code (Arduino IDE)
4. ESP32 motor control code

5. Frontend code (HTML/TS)

6. Setup instructions:
   - Dependencies
   - Model training
   - Running system

-----------------------------------
⚙️ AI MODEL DETAILS
-----------------------------------

Use:
- YOLOv8 pretrained model
- Fine-tune on garbage dataset:
   - Classes: plastic, paper, metal, garbage pile

Datasets:
- Suggest open datasets
- Provide training script

-----------------------------------
🔌 COMMUNICATION
-----------------------------------

- ESP32 → Laptop: WiFi stream
- Laptop → ESP32: HTTP commands
- Backend → Frontend: REST API

-----------------------------------
🚨 CONSTRAINTS
-----------------------------------

- Optimize for low latency
- Work on local machine (no cloud required initially)
- Modular code
- Clear comments

-----------------------------------
💡 BONUS
-----------------------------------

- Add sound alert
- Add SMS/notification system
- Add heatmap of garbage zones

-----------------------------------

Start by:
1. Designing folder structure
2. Writing MVP detection pipeline
3. Then expand step-by-step