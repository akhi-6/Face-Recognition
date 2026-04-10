# Face-Recognition
A face recognition system that identifies and verifies individuals using facial features. Built using computer vision and deep learning techniques, this project can be used for authentication, attendance systems, and security applications.

🎓 Face Recognition Attendance System

📌 Project Description
The Face Recognition Attendance System is an AI-based application that automatically detects and recognizes human faces using a webcam and marks attendance digitally.
This system uses computer vision and machine learning techniques to identify individuals in real-time and record their attendance along with name, roll number, and timestamp in an Excel file.


## 🎯 Key Features

* 👤 Real-time face detection using webcam
* 🧠 Face recognition using pre-trained encodings
* 🆕 Auto-registration of new users (name + roll number)
* 📁 Multiple images per person (better accuracy)
* 📊 Attendance stored in Excel file
* ⏱️ Time-based logging
* ⚡ Fast and optimized (threading + frame skipping)
* 🪟 GUI popup for user input (no terminal blocking)

## 🛠️ Technologies Used

* **Programming Language:** Python
* **Computer Vision:** OpenCV
* **Face Recognition:** face_recognition
* **Numerical Processing:** NumPy
* **Excel Handling:** openpyxl
* **GUI Input:** Tkinter
* **Threading:** Python built-in threading module


## 📦 Required Libraries

Install all dependencies using:

pip install opencv-python face-recognition numpy openpyxl

> ⚠️ Note: `face-recognition` requires `dlib`. If installation fails, install `dlib` manually first.


## ⚙️ System Requirements

* Python 3.8 – 3.11
* Webcam (internal/external)
* Windows / Linux / macOS
* Minimum 4GB RAM (8GB recommended)

## 📁 Project Structure


FaceRecognitionProject/
│
├── known_faces/
│   ├── akhi_101/
│   │   ├── 1.jpg
│   │   ├── 2.jpg
│   ├── gita_102/
│
├── attendance.xlsx
├── main.py
```

---

## ▶️ How to Run the Project

### Step 1: Install Python

Download and install Python from
👉 [https://www.python.org](https://www.python.org)


### Step 2: Install Libraries

Open terminal / command prompt:

pip install opencv-python face-recognition numpy openpyxl

### Step 3: Run the Program

python main.py

### Step 4: Using the System

1. Camera will open 🎥
2. If a **known person appears** → attendance marked automatically
3. If an **unknown face appears**:

   * Popup will ask:

     * Enter Name
     * Enter Roll Number
   * Face will be saved 📁
4. Next time → automatically recognized ✅


## 📊 Output

### 🖥️ Live Screen

* Shows face box
* Displays:

  akhi (101) 0.87

### 📁 Excel File (attendance.xlsx)

| Name | Roll No | Time     |
| ---- | ------- | -------- |
| akhi | 101     | 10:32:45 |


## 🧠 Conclusion

This project demonstrates the practical use of **AI and computer vision** in real-world applications. It provides a smart, automated, and efficient solution for attendance management systems.

