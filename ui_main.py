import cv2
import dlib
from imutils import face_utils
from PIL import Image
import customtkinter as ctk

from detector_eye_blink import blinked
from detector_head_pose import head_tilt
from utils_alarm import play_alarm, stop_alarm
from config import *

ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")


class DDSApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        self.title("Drowsiness Detection System")
        self.geometry("1000x650")

        # ---------------- CAMERA ----------------
        self.cap = None

        # ---------------- MODELS ----------------
        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor(PREDICTOR_PATH)

        # ---------------- STATES ----------------
        self.sleep = 0
        self.drowsy = 0
        self.active = 0
        self.status = "Idle"
        self.alarm_enabled = True

        # ---------------- UI LAYOUT ----------------
        self.grid_columnconfigure(0, weight=3)
        self.grid_columnconfigure(1, weight=1)

        # Video Frame
        self.video_label = ctk.CTkLabel(self, text="")
        self.video_label.grid(row=0, column=0, padx=10, pady=10)

        # Right Panel
        self.control_panel = ctk.CTkFrame(self)
        self.control_panel.grid(row=0, column=1, sticky="ns", padx=10, pady=10)

        # Title
        self.title_label = ctk.CTkLabel(
            self.control_panel,
            text="DDS Control Panel",
            font=("Arial", 20, "bold")
        )
        self.title_label.pack(pady=20)

        # Status
        self.status_label = ctk.CTkLabel(
            self.control_panel,
            text="Status: Idle",
            font=("Arial", 16)
        )
        self.status_label.pack(pady=10)

        # Buttons
        self.start_btn = ctk.CTkButton(
            self.control_panel,
            text="Start Camera",
            command=self.start_camera
        )
        self.start_btn.pack(pady=10, fill="x", padx=20)

        self.stop_btn = ctk.CTkButton(
            self.control_panel,
            text="Stop Camera",
            command=self.stop_camera
        )
        self.stop_btn.pack(pady=10, fill="x", padx=20)

        self.alarm_btn = ctk.CTkButton(
            self.control_panel,
            text="Alarm: ON",
            command=self.toggle_alarm
        )
        self.alarm_btn.pack(pady=10, fill="x", padx=20)

    # ---------------- CAMERA CONTROL ----------------
    def start_camera(self):
        if self.cap is None:
            self.cap = cv2.VideoCapture(0)
            self.update_frame()

    def stop_camera(self):
        if self.cap:
            self.cap.release()
            self.cap = None
            stop_alarm()
            self.status = "Stopped"
            self.update_status()

    def toggle_alarm(self):
        self.alarm_enabled = not self.alarm_enabled
        text = "Alarm: ON" if self.alarm_enabled else "Alarm: OFF"
        self.alarm_btn.configure(text=text)

    # ---------------- MAIN LOOP ----------------
    def update_frame(self):
        if self.cap is None:
            return

        ret, frame = self.cap.read()
        if not ret:
            return

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.detector(gray)

        for face in faces:
            shape = self.predictor(gray, face)
            shape = face_utils.shape_to_np(shape)

            left = blinked(shape[36], shape[37], shape[38],
                           shape[41], shape[40], shape[39])
            right = blinked(shape[42], shape[43], shape[44],
                            shape[47], shape[46], shape[45])

            if left == 0 or right == 0:
                self.sleep += 1
                self.drowsy = self.active = 0

                if self.sleep > SLEEP_FRAMES:
                    self.status = "SLEEPING"
                    if self.alarm_enabled:
                        play_alarm(ALARM_SOUND)

            elif left == 1 or right == 1:
                self.drowsy += 1
                self.sleep = self.active = 0

                if self.drowsy > DROWSY_FRAMES:
                    self.status = "DROWSY"
                    if self.alarm_enabled:
                        play_alarm(ALARM_SOUND)

            else:
                self.active += 1
                self.sleep = self.drowsy = 0

                if self.active > 6:
                    self.status = "ACTIVE"
                    stop_alarm()

            if head_tilt(shape) > 0.5:
                self.status = "HEAD TILT"
                if self.alarm_enabled:
                    play_alarm(ALARM_SOUND)

        self.update_status()

        # Convert frame → UI
        frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        img = Image.fromarray(frame)
        imgtk = ctk.CTkImage(light_image=img, size=(700, 500))

        self.video_label.configure(image=imgtk)
        self.video_label.image = imgtk

        self.after(10, self.update_frame)
        

    # ---------------- STATUS UPDATE ----------------
    def update_status(self):
        self.status_label.configure(text=f"Status: {self.status}")


# ---------------- RUN ----------------
if __name__ == "__main__":
    app = DDSApp()
    app.mainloop()