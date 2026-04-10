import cv2
import threading
import time
from .detection import GarbageDetector

class StreamHandler:
    def __init__(self, stream_url, mock=False):
        self.stream_url = stream_url
        self.mock = mock
        self.detector = GarbageDetector()
        self.running = False
        self.latest_frame = None
        self.latest_detections = []
    
    def start(self):
        self.running = True
        self.thread = threading.Thread(target=self._update)
        self.thread.start()

    def _update(self):
        print(f"Connecting to stream: {self.stream_url}")
        cap = cv2.VideoCapture(self.stream_url)
        
        while self.running:
            ret, frame = cap.read()
            if not ret:
                if self.mock:
                    # Loop video if mocking
                    cap.set(cv2.CAP_PROP_POS_FRAMES, 0)
                    continue
                else:
                    print("Stream disconnected. Reconnecting...")
                    time.sleep(2)
                    cap = cv2.VideoCapture(self.stream_url)
                    continue

            # Run detection
            detections, annotated_frame = self.detector.analyze_frame(frame)
            
            # Store results for API/Dashboard to fetch
            self.latest_frame = annotated_frame
            self.latest_detections = detections
            
            # Optionally sleep for low FPS processing (e.g., 2 FPS)
            time.sleep(0.5)
            
        cap.release()

    def stop(self):
        self.running = False
        self.thread.join()
