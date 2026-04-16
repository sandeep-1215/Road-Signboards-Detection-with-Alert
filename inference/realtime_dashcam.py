from ultralytics import YOLO
import cv2
import time
import os
import csv
import sys

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from voice.voice_alert import speak_alert, is_speaking

# ---------------- RESET ALERT CSV ----------------
csv_path = "../documentation/alert_data.csv"
if os.path.exists(csv_path):
    os.remove(csv_path)

# ---------------- LOAD MODEL ----------------
model = YOLO("../runs/detect/road_sign_detection/weights/best.pt")

# ---------------- SMART CAMERA SELECTION (FIXED) ----------------
def get_preferred_camera():
    valid_cams = []

    for i in range(5):
        cap = cv2.VideoCapture(i)
        if cap.isOpened():
            ret, frame = cap.read()

            # ✅ Only accept REAL frames
            if ret and frame is not None:
                h, w = frame.shape[:2]

                if h > 0 and w > 0:
                    valid_cams.append(i)

            cap.release()

    print("Valid cameras:", valid_cams)

    # Prefer external camera (Camo)
    for cam_index in valid_cams:
        if cam_index != 0:
            print(f"Using external camera: {cam_index}")
            return cv2.VideoCapture(cam_index)

    print("Using laptop camera")
    return cv2.VideoCapture(0)


cap = get_preferred_camera()

cv2.namedWindow("Road Sign Detection", cv2.WINDOW_NORMAL)

# ---------------- SETTINGS ----------------
CONF_DETECTION = 0.55
CONF_ALERT = 0.6
FRAME_CONFIRM = 2
MIN_TIME = 0.2

last_label = None
consecutive_count = 0
last_alerted_label = None
first_seen_time = None

paused = False
prev_time = time.time()

while True:

    if not paused:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame, imgsz=960, conf=CONF_DETECTION, iou=0.75, verbose=False)

        current_label = None
        current_conf = 0

        for r in results:
            if len(r.boxes) > 0:
                boxes = r.boxes
                confs = boxes.conf.cpu().numpy()

                valid_indices = [i for i, c in enumerate(confs) if c > CONF_DETECTION]

                if valid_indices:
                    best_index = max(valid_indices, key=lambda i: confs[i])
                    box = boxes[best_index]

                    cls_id = int(box.cls[0])
                    current_conf = float(box.conf[0])
                    current_label = model.names[cls_id]

                    x1, y1, x2, y2 = map(int, box.xyxy[0])

                    color = (0, 255, 0) if current_conf > CONF_ALERT else (0, 255, 255)

                    cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                    cv2.putText(frame,
                                f"{current_label} {current_conf:.2f}",
                                (x1, y1 - 10),
                                cv2.FONT_HERSHEY_SIMPLEX,
                                0.6, color, 2)

        # ---------------- ALERT LOGIC ----------------
        current_time = time.time()

        if current_label is not None:
            if current_label != last_label:
                first_seen_time = current_time
                consecutive_count = 1
            else:
                consecutive_count += 1

            if (
                current_conf > CONF_ALERT and
                consecutive_count >= FRAME_CONFIRM and
                (current_time - first_seen_time) > MIN_TIME and
                current_label != last_alerted_label and
                not is_speaking
            ):
                speak_alert(current_label)
                last_alerted_label = current_label

                timestamp = time.strftime("%Y%m%d_%H%M%S")
                frame_dir = "../documentation/alert_frames"
                os.makedirs(frame_dir, exist_ok=True)

                cv2.imwrite(os.path.join(frame_dir, f"{timestamp}_{current_label}.jpg"), frame)

                file_exists = os.path.isfile(csv_path)
                with open(csv_path, mode='a', newline='') as csvfile:
                    writer = csv.writer(csvfile)

                    if not file_exists:
                        writer.writerow(["timestamp", "label", "confidence"])

                    writer.writerow([timestamp, current_label, round(current_conf, 3)])

            last_label = current_label
        else:
            last_label = None
            consecutive_count = 0
            first_seen_time = None
            last_alerted_label = None

        # ---------------- FPS ----------------
        fps = 1 / (time.time() - prev_time)
        prev_time = time.time()

        cv2.putText(frame, f"FPS: {int(fps)}",
                    (20, 40),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8, (0, 255, 255), 2)

    # ---------------- ADAPTIVE DISPLAY ----------------
    h, w = frame.shape[:2]

    if h > w:
        new_w, new_h = 400, 700   # vertical
    else:
        new_w, new_h = 900, 600   # horizontal

    resized_frame = cv2.resize(frame, (new_w, new_h))

    cv2.imshow("Road Sign Detection", resized_frame)
    cv2.resizeWindow("Road Sign Detection", new_w, new_h)

    # ---------------- CONTROLS ----------------
    key = cv2.waitKey(1) & 0xFF

    if key == ord('p'):
        paused = not paused
        print("Paused" if paused else "Resumed")

    elif key == ord('q'):
        print("Exiting stream")
        break

cap.release()
cv2.destroyAllWindows()