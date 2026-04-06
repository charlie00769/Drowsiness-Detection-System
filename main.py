import cv2
import dlib
from imutils import face_utils

from detector_eye_blink import blinked
from detector_head_pose import head_tilt
from utils_alarm import play_alarm, stop_alarm
from config import *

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
status = "Initializing..."

# ---------------- MAIN LOOP ----------------
while True:
    ret, frame = cap.read()

    if not ret:
        print("Camera error")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = detector(gray)

    for face in faces:
        shape = predictor(gray, face)
        shape = face_utils.shape_to_np(shape)

        # -------- BLINK DETECTION --------
        left = blinked(shape[36], shape[37], shape[38],
                       shape[41], shape[40], shape[39])
        right = blinked(shape[42], shape[43], shape[44],
                        shape[47], shape[46], shape[45])

        # -------- STATE LOGIC --------
        if left == 0 or right == 0:
            sleep += 1
            drowsy = 0
            active = 0

            if sleep > SLEEP_FRAMES:
                status = "SLEEPING !!!"
                play_alarm(ALARM_SOUND)

        elif left == 1 or right == 1:
            drowsy += 1
            sleep = 0
            active = 0

            if drowsy > DROWSY_FRAMES:
                status = "DROWSY !"
                play_alarm(ALARM_SOUND)

        else:
            active += 1
            sleep = 0
            drowsy = 0

            if active > 6:
                status = "ACTIVE :)"
                stop_alarm()   # ✅ stops alarm immediately

        # -------- HEAD TILT --------
        if head_tilt(shape) > 0.5:
            status = "HEAD TILTED !!!"
            play_alarm(ALARM_SOUND)

        # -------- DISPLAY --------
        cv2.putText(frame, status, (100, 100),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0, 255, 0), 3)

    cv2.imshow("Drowsiness Detection System", frame)

    # ESC to exit
    if cv2.waitKey(1) & 0xFF == 27:
        break

# ---------------- CLEANUP ----------------
stop_alarm()
cap.release()
cv2.destroyAllWindows()