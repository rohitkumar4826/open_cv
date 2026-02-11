import cv2

cap= cv2.VideoCapture(0)

frame_width= int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
frame_height= int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

codec = cv2.VideoWriter_fourcc(*'XVID')
recorder= cv2.VideoWriter("recorded_video.avi",codec,20.0,(frame_width,frame_height))

while True:
    ret, frame= cap.read()
    if not ret:
        print("Error: Could not read frame.")
        break
    recorder.write(frame)
    cv2.imshow("Video Recorder", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        print("Quitting recording......")
        break
    
cap.release()
recorder.release()
cv2.destroyAllWindows()