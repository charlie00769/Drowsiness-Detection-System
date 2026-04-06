import cv2
import numpy as np
import dlib
from imutils import face_utils
from playsound import playsound
import threading
import os

# ---------------- PATH SETUP ----------------
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PREDICTOR_PATH = os.path.join(BASE_DIR, "shape_predictor_68_face_landmarks.dat")
ALARM_SOUND = os.path.join(BASE_DIR, "alert_sound.mp3")  # your uploaded file

# ---------------- CHECK FILES ----------------
if not os.path.exists(PREDICTOR_PATH):
    raise FileNotFoundError(f"Missing file: {PREDICTOR_PATH}")

if not os.path.exists(ALARM_SOUND):
    raise FileNotFoundError(f"Missing file: {ALARM_SOUND}")

# ---------------- CAMERA ----------------
cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

if not cap.isOpened():
    raise Exception("Camera not accessible")

# ---------------- MODELS ----------------
detector = dlib.get_frontal_face_detector()
predictor = dlib.shape_predictor(PREDICTOR_PATH)

# ---------------- VARIABLES ----------------
sleep = 0
drowsy = 0
active = 0
status = ""
color = (0, 0, 0)

alarm_playing = False  # prevent multiple triggers

# ---------------- FUNCTIONS ----------------
def compute(ptA, ptB):
    return np.linalg.norm(ptA - ptB)

def blinked(a, b, c, d, e, f):
    up = compute(b, d) + compute(c, e)
    down = compute(a, f)

    if down == 0:
        return 2

    ratio = up / (2.0 * down)

    if ratio > 0.25:
        return 2
    elif ratio > 0.21:
        return 1
    else:
        return 0

def head_tilt(shape):
    x1, y1 = shape[0]
    x2, y2 = shape[16]

    if (x2 - x1) == 0:
        return 0

    slope = (y2 - y1) / (x2 - x1)
    return abs(slope)

def play_alarm():
    global alarm_playing
    if alarm_playing:
        return
    alarm_playing = True

    def sound():
        global alarm_playing
        try:
            playsound(ALARM_SOUND)
        except:
            pass
        alarm_playing = False

    threading.Thread(target=sound, daemon=True).start()

# ---------------- MAIN LOOP ----------------
while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera error")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector(gray)

    for face in faces:
        x1, y1 = face.left(), face.top()
        x2, y2 = face.right(), face.bottom()

        cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)

        shape = predictor(gray, face)
        shape = face_utils.shape_to_np(shape)

        # -------- BLINK DETECTION --------
        left = blinked(shape[36], shape[37], shape[38],
                       shape[41], shape[40], shape[39])
        right = blinked(shape[42], shape[43], shape[44],
                        shape[47], shape[46], shape[45])

        if left == 0 or right == 0:
            sleep += 1
            drowsy = 0
            active = 0

            if sleep > 6:
                status = "SLEEPING !!!"
                color = (0, 0, 255)
                play_alarm()

        elif left == 1 or right == 1:
            sleep = 0
            active = 0
            drowsy += 1

            if drowsy > 6:
                status = "DROWSY !"
                color = (0, 0, 255)
                play_alarm()

        else:
            sleep = 0
            drowsy = 0
            active += 1

            if active > 6:
                status = "ACTIVE :)"
                color = (0, 255, 0)

        # -------- HEAD TILT --------
        tilt = head_tilt(shape)

        if tilt > 0.5:
            status = "HEAD TILTED !!!"
            color = (255, 255, 255)
            play_alarm()

        # -------- DRAW LANDMARKS --------
        for (x, y) in shape:
            cv2.circle(frame, (x, y), 1, (255, 255, 0), -1)

        cv2.putText(frame, status, (100, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)

    cv2.imshow("Drowsiness Detection", frame)

    if cv2.waitKey(1) & 0xFF == 27:
        break

# ---------------- CLEANUP ----------------
cap.release()
cv2.destroyAllWindows()