import speech_recognition as sr
import pyttsx3
import os
import threading
import queue
import time
import webbrowser
import tkinter as tk
import pyautogui
import math
import cv2
import numpy as np
import numexpr as ne
import psutil
from datetime import datetime
from openai import OpenAI

# --- CONFIG ---
OPENAI_API_KEY = "sk-proj-3OYNH..."  # Your Key
client = OpenAI(api_key=OPENAI_API_KEY)
WAKE_WORD = "arise"


class IgrisTitan:
    def __init__(self):
        self.is_speaking = False
        self.auth_user = False
        self.angle = 0
        self.speech_queue = queue.Queue()

        # 1. Face Engine
        self.model_path = "igris_brain.yml"
        self.face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        self.face_recognizer = cv2.face.LBPHFaceRecognizer_create()

        # 2. Voice Setup
        self.engine = pyttsx3.init()
        self.engine.setProperty('rate', 220)
        self.recognizer = sr.Recognizer()
        self.recognizer.energy_threshold = 300
        self.recognizer.dynamic_energy_threshold = True

        self.root = tk.Tk()
        self.setup_gui()

        # 3. Threads
        threading.Thread(target=self.speech_worker, daemon=True).start()
        threading.Thread(target=self.face_unlock_protocol, daemon=True).start()

        self.speak("System encrypted. Say ARISE after verification to initiate commands.")
        self.root.mainloop()

    # --- THE HANDSHAKE: FACE -> WAKE WORD ---
    def face_unlock_protocol(self):
        if not os.path.exists(self.model_path): self.train_face()
        self.face_recognizer.read(self.model_path)
        cap = cv2.VideoCapture(0)

        while not self.auth_user:
            ret, frame = cap.read()
            if not ret: continue
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.2, 5)
            for (x, y, w, h) in faces:
                id, conf = self.face_recognizer.predict(gray[y:y + h, x:x + w])
                if id == 1 and conf < 70:
                    cap.release()
                    cv2.destroyAllWindows()
                    self.auth_user = True
                    self.speak("Identity verified. Arise, Shadow.")
                    # MIC STARTS NOW
                    threading.Thread(target=self.listen_for_wake_word, daemon=True).start()
                    return
            time.sleep(0.1)

    # --- WAKE WORD DETECTION ---
    def listen_for_wake_word(self):
        print(f"--- WAITING FOR WAKE WORD: {WAKE_WORD} ---")
        while True:
            with sr.Microphone() as source:
                try:
                    audio = self.recognizer.listen(source, timeout=None, phrase_time_limit=3)
                    text = self.recognizer.recognize_google(audio).lower()
                    if WAKE_WORD in text:
                        self.speak("Online and waiting.")
                        self.main_command_loop()
                except:
                    pass

    def main_command_loop(self):
        """Active listening after Wake Word is triggered"""
        with sr.Microphone() as source:
            try:
                print("Listening for command...")
                audio = self.recognizer.listen(source, timeout=5, phrase_time_limit=5)
                cmd = self.recognizer.recognize_google(audio).lower()
                self.handle_jarvis_logic(cmd)
            except:
                print("No command detected.")

    # --- JARVIS SUPREME LOGIC (Math, Stats, Apps) ---
    def handle_jarvis_logic(self, cmd):
        print(f"Executing: {cmd}")

        # 1. MATH CALCULATIONS
        if any(op in cmd for op in ["plus", "minus", "times", "divided", "multiplied", "square root"]):
            try:
                # Basic cleaning for math
                math_query = cmd.replace("plus", "+").replace("minus", "-").replace("times", "*").replace("divided by",
                                                                                                          "/").replace(
                    "multiplied by", "*")
                # Extract numbers and operators
                calc = "".join([c for c in math_query if c in "0123456789+-*/.() "])
                result = ne.evaluate(calc)
                self.speak(f"The result is {result}")
                return
            except:
                self.speak("Calculation failed."); return

        # 2. SYSTEM STATS (JARVIS STYLE)
        if "system status" in cmd or "battery" in cmd:
            cpu = psutil.cpu_percent()
            ram = psutil.virtual_memory().percent
            self.speak(f"CPU usage is at {cpu} percent. Memory is at {ram} percent. All systems stable.")
            return

        if "time" in cmd:
            now = datetime.now().strftime("%I:%M %p")
            self.speak(f"The current time is {now}")
            return

        # 3. TYPICAL JARVIS COMMANDS
        if "lock" in cmd:
            self.speak("Locking station.")
            os.system("rundll32.exe user32.dll,LockWorkStation")
        elif "volume up" in cmd:
            pyautogui.press("volumeup")
        elif "screenshot" in cmd:
            pyautogui.screenshot(f"Igris_Capture_{int(time.time())}.png")
            self.speak("Screen captured.")
        elif "youtube" in cmd:
            self.speak("Opening YouTube.")
            webbrowser.open("https://youtube.com")

        # 4. AI BRAIN
        else:
            try:
                res = client.chat.completions.create(model="gpt-3.5-turbo", messages=[{"role": "user", "content": cmd}])
                self.speak(res.choices[0].message.content)
            except:
                webbrowser.open(f"https://www.google.com/search?q={cmd}")

    # --- UI & SPEECH ---
    def setup_gui(self):
        self.root.attributes("-topmost", True, "-alpha", 0.9, "-transparentcolor", "black")
        self.root.overrideredirect(True)
        self.root.geometry("260x260+40+40")
        self.canvas = tk.Canvas(self.root, width=260, height=260, bg='black', highlightthickness=0)
        self.canvas.pack()
        self.animate_hud()

    def animate_hud(self):
        self.canvas.delete("all")
        color = "#ff3300" if self.is_speaking else ("#00f2ff" if self.auth_user else "#ffff00")
        self.angle += 4
        c = 130
        for i in range(0, 360, 45):
            self.canvas.create_arc(c - 110, c - 110, c + 110, c + 110, outline=color, width=3, style='arc',
                                   start=self.angle + i, extent=30)
        self.canvas.create_oval(c - 35, c - 35, c + 35, c + 35, fill=color, outline="")
        self.root.after(20, self.animate_hud)

    def speak(self, text):
        self.speech_queue.put(text)

    def speech_worker(self):
        while True:
            t = self.speech_queue.get();
            self.is_speaking = True
            try:
                self.engine.say(t); self.engine.runAndWait()
            except:
                pass
            self.is_speaking = False

    def train_face(self):
        cap = cv2.VideoCapture(0)
        samples, ids, count = [], [], 0
        while count < 30:
            ret, frame = cap.read()
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            faces = self.face_cascade.detectMultiScale(gray, 1.3, 5)
            for (x, y, w, h) in faces:
                count += 1
                samples.append(gray[y:y + h, x:x + w]);
                ids.append(1)
            cv2.imshow("Scanning...", frame);
            cv2.waitKey(1)
        cap.release();
        cv2.destroyAllWindows()
        self.face_recognizer.train(samples, np.array(ids))
        self.face_recognizer.save(self.model_path)


if __name__ == "__main__":
    IgrisTitan()