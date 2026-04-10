import cv2
import face_recognition
import os
import numpy as np
from datetime import datetime
from openpyxl import Workbook, load_workbook
import threading
import tkinter as tk
from tkinter import simpledialog


# 🔹 Load faces
def load_known_faces(base_dir="known_faces"):
    encodings, names, rolls = [], [], []

    if not os.path.exists(base_dir):
        os.makedirs(base_dir)

    for person in os.listdir(base_dir):
        path = os.path.join(base_dir, person)

        if not os.path.isdir(path):
            continue

        try:
            name, roll = person.split("_")
        except:
            continue

        for img in os.listdir(path):
            img_path = os.path.join(path, img)

            try:
                image = face_recognition.load_image_file(img_path)
                enc = face_recognition.face_encodings(image)

                if enc:
                    encodings.append(enc[0])
                    names.append(name)
                    rolls.append(roll)
            except:
                pass

    return encodings, names, rolls


# 🔹 Save face
def save_face(face_img, name, roll):
    folder = f"known_faces/{name}_{roll}"

    if not os.path.exists(folder):
        os.makedirs(folder)

    count = len(os.listdir(folder))
    file_path = f"{folder}/{count+1}.jpg"

    cv2.imwrite(file_path, face_img)
    print(f"[INFO] Saved {file_path}")


# 🔹 Attendance
def mark_attendance(name, roll):
    file = "attendance.xlsx"

    if not os.path.exists(file):
        wb = Workbook()
        ws = wb.active
        ws.append(["Name", "Roll No", "Time"])
        wb.save(file)

    wb = load_workbook(file)
    ws = wb.active

    data = [(r[0].value, r[1].value) for r in ws.iter_rows(min_row=2)]

    if (name, roll) not in data:
        now = datetime.now().strftime("%H:%M:%S")
        ws.append([name, roll, now])
        wb.save(file)
        print(f"[ATTENDANCE] {name} marked")


# 🔹 GUI input (NON-BLOCKING)
def get_user_input(callback):
    def thread_func():
        root = tk.Tk()
        root.withdraw()

        name = simpledialog.askstring("New Face", "Enter Name:")
        roll = simpledialog.askstring("New Face", "Enter Roll Number:")

        root.destroy()

        if name and roll:
            callback(name, roll)

    threading.Thread(target=thread_func).start()


# 🔹 MAIN
def main():
    known_encodings, known_names, known_rolls = load_known_faces()

    video = cv2.VideoCapture(0)

    process_frame = True
    face_data = []
    asking = False

    while True:
        ret, frame = video.read()
        if not ret:
            break

        if process_frame:
            small = cv2.resize(frame, (0, 0), fx=0.5, fy=0.5)
            rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

            faces = face_recognition.face_locations(rgb)
            encodings = face_recognition.face_encodings(rgb, faces)

            face_data = []

            for (top, right, bottom, left), face_encoding in zip(faces, encodings):

                distances = face_recognition.face_distance(known_encodings, face_encoding)

                name = "Unknown"
                roll = ""
                confidence = 0

                if len(distances) > 0:
                    best = np.argmin(distances)
                    confidence = 1 - distances[best]

                    if confidence > 0.5:
                        name = known_names[best]
                        roll = known_rolls[best]

                # scale
                top *= 2
                right *= 2
                bottom *= 2
                left *= 2

                face_data.append((top, right, bottom, left, name, roll, confidence))

                # 🆕 Non-blocking popup
                if name == "Unknown" and not asking:
                    asking = True

                    def save_callback(n, r):
                        nonlocal known_encodings, known_names, known_rolls, asking
                        save_face(frame[top:bottom, left:right], n, r)
                        known_encodings, known_names, known_rolls = load_known_faces()
                        asking = False

                    get_user_input(save_callback)

                else:
                    if name != "Unknown":
                        mark_attendance(name, roll)

        process_frame = not process_frame

        # 🎨 Draw
        for (top, right, bottom, left, name, roll, confidence) in face_data:
            cv2.rectangle(frame, (left, top), (right, bottom), (0,255,0), 2)

            label = f"{name} ({roll}) {confidence:.2f}"
            cv2.putText(frame, label, (left, top-10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0,255,0), 2)

        cv2.imshow("Ultra Fast Face Recognition", frame)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    video.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    main()