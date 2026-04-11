import traceback
import warnings
warnings.filterwarnings("ignore", category=UserWarning, module="deep_sort_realtime.embedder.embedder_pytorch")

try:
    from deep_sort_realtime.deepsort_tracker import DeepSort
except ImportError:
    DeepSort = None

class Tracker:
    def __init__(self):
        if DeepSort:
            print("Initializing DeepSORT Tracker...")
            self.tracker = DeepSort(max_age=30, n_init=3)
        else:
            print("Warning: deep_sort_realtime not installed. Falling back to empty tracker.")
            self.tracker = None
        
    def update(self, detections, frame):
        """
        detections: [{"class": str, "confidence": float, "bbox": [x1, y1, x2, y2]}]
        Returns: list of tracked objects formatted as dicts.
        """
        if not self.tracker:
            return []
            
        try:
            bbs = []
            for det in detections:
                x1, y1, x2, y2 = det["bbox"]
                w = x2 - x1
                h = y2 - y1
                # Format: ([left,top,w,h], confidence, detection_class)
                bbs.append(([int(x1), int(y1), int(w), int(h)], det["confidence"], det["class"]))
                
            tracks = self.tracker.update_tracks(bbs, frame=frame)
            
            tracked_objects = []
            for track in tracks:
                if not track.is_confirmed() or track.time_since_update > 1:
                    continue
                    
                track_id = track.track_id
                ltrb = track.to_ltrb() # left, top, right, bottom
                cls_name = track.det_class if track.det_class else "unknown"

                tracked_objects.append({
                    "track_id": track_id,
                    "class": cls_name,
                    "bbox": [int(ltrb[0]), int(ltrb[1]), int(ltrb[2]), int(ltrb[3])]
                })
                
            return tracked_objects
        except Exception as e:
            print(f"Tracker update error: {e}")
            traceback.print_exc()
            return []
