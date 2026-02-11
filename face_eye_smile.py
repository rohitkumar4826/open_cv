import cv2 

face_cascade = cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
eye_cascade = cv2.CascadeClassifier("haarcascade_eye.xml")
smile_cascade = cv2.CascadeClassifier("haarcascade_smile.xml")

cap = cv2.VideoCapture(0)

if not cap.isOpened():
    print("Error: Could not open video.")
else:
    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error: Could not read frame.")
        else:
            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            face = face_cascade.detectMultiScale(gray, 1.1, 5)
            
            for (x, y, w, h) in face:
                cv2.rectangle(frame, (x, y), (x + w, y + h), (255, 0, 0), 2)
                
                roi_gray = gray[y:y + h, x:x + w]
                roi_color = frame[y:y + h, x:x + w]
                
                eyes = eye_cascade.detectMultiScale(roi_gray, 1.1, 10)
                if len(eyes) > 0:
                    cv2.putText(frame, "Eyes Detected", (x, y-50), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
                    for (ex, ey, ew, eh) in eyes:
                        cv2.rectangle(roi_color, (ex, ey), (ex + ew, ey + eh), (0, 255, 0), 2)
                        
                smiles = smile_cascade.detectMultiScale(roi_gray, 1.7, 20)
                if len(smiles) > 0:
                    cv2.putText(frame, "Smile Detected", (x, y-30), cv2.FONT_HERSHEY_SIMPLEX, 0.6, (0, 255, 0), 1)
                    for (sx, sy, sw, sh) in smiles:
                        cv2.rectangle(roi_color, (sx, sy), (sx + sw, sy + sh), (255, 0, 0), 2)
                    
            cv2.imshow("Face, Eye and Smile Detection", frame)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                print("Quitting......")
                break
            
    cap.release()
    cv2.destroyAllWindows()