#  Pedestrian Intent Prediction System

##  Overview

This project presents an intelligent system designed to **predict pedestrian crossing intent** using motion-based features and machine learning techniques.
Unlike traditional systems that react after detecting a pedestrian, this model focuses on **anticipating behavior in advance**, thereby improving road safety.

---

##  Objective

To develop a system that:

* Detects pedestrians using annotated datasets
* Tracks motion across frames
* Extracts behavioral features such as speed and direction
* Predicts crossing intent using a machine learning model
* Generates real-time alerts to simulate driver warning systems

---

##  Methodology

The system follows a modular pipeline:

```
Video Input → Detection → Tracking → Feature Extraction → SVM Prediction → Alert Generation → Communication
```

### 🔹 Key Components

* **Detection**: Uses dataset-provided bounding boxes (YOLO annotations)
* **Tracking**: Monitors pedestrian movement across frames
* **Feature Extraction**: Computes motion features like speed and direction
* **Prediction Model**: Support Vector Machine (SVM) classifier
* **Alert System**: Generates warnings when crossing probability exceeds a threshold
* **Communication Module**: Sends alerts to a simulated vehicle system using socket programming

---

##  Technologies Used

* Python
* OpenCV
* Scikit-learn (SVM)
* NumPy
* Socket Programming

---

## Dataset

* JAAD (Joint Attention in Autonomous Driving) Dataset
* YOLO-format annotations used for bounding box extraction

---

##  Features

* Real-time video processing
* Motion-based behavior analysis
* Machine learning-based prediction
* Simulated Vehicle-to-Infrastructure (V2I) communication
* Modular and extensible architecture

---

##  Results

* Successfully detects and tracks pedestrian movement
* Predicts crossing intent using SVM model
* Generates alerts when probability exceeds threshold
* Demonstrates end-to-end pipeline for intelligent safety systems

---

## Limitations

* Current implementation uses dataset annotations instead of live detection
* Model is trained on limited synthetic feature data
* Handles single pedestrian scenario

---

##  Future Enhancements

* Integration with real-time object detection models
* Handling multiple pedestrians simultaneously
* Improved training using real-world datasets
* Deployment in real-time embedded systems
* Integration with Advanced Driver Assistance Systems (ADAS)

---

##  Key Learning Outcomes

* Computer vision pipeline design
* Feature engineering for behavioral prediction
* Machine learning model implementation (SVM)
* Real-time system simulation
* Network-based communication between modules

---

##  Conclusion

This project demonstrates a **proactive approach to road safety** by predicting pedestrian intent rather than reacting to events.
It serves as a foundational prototype for intelligent transportation and autonomous driving systems.

---

##  Author

**Khadijah Mujibir Rahman**
B.E. Computer Science and Engineering

---

##  Repository

> This project is version-controlled and maintained using GitHub.
