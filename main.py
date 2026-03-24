import cv2
from detection import detect_pedestrian
from tracking import track
from features import extract_features
from prediction import predict
from communication import send_alert

cap = cv2.VideoCapture("video.mp4")

alert_sent = False  # 🔥 prevent repeated alerts

while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    # Step 1: Detection
    x, y, w, h = detect_pedestrian(frame)

    # Draw bounding box
    cv2.rectangle(frame, (x,y), (x+w,y+h), (0,255,0), 2)

    # Step 2: Tracking
    speed = track(x)

    # Step 3: Feature extraction
    speed, direction = extract_features(speed)

    # Step 4: Prediction
    prob = predict(speed, direction)

    # Debug output
    print("Speed:", speed, "Probability:", prob)

    # Step 5: Alert trigger
    if prob > 0.7 and not alert_sent:
        send_alert()
        alert_sent = True

    # Display alert
    if alert_sent:
        cv2.putText(frame, "🚨 ALERT!", (50,50),
                    cv2.FONT_HERSHEY_SIMPLEX, 1, (0,0,255), 3)

    # Display info
    cv2.putText(frame, f"Speed: {speed}", (50,100),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)

    cv2.putText(frame, f"Direction: {direction}", (50,130),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,255,0), 2)

    cv2.putText(frame, f"Probability: {prob:.2f}", (50,160),
                cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255,0,0), 2)

    cv2.imshow("Pedestrian Intent System", frame)

    if cv2.waitKey(30) & 0xFF == 27:
        break

cap.release()
cv2.destroyAllWindows()