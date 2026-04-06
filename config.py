import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

PREDICTOR_PATH = os.path.join(BASE_DIR, "shape_predictor_68_face_landmarks.dat")
ALARM_SOUND = os.path.join(BASE_DIR, "alert_sound.mp3")

SLEEP_FRAMES = 6
DROWSY_FRAMES = 6