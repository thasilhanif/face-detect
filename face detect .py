import cv2
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
if face_cascade.empty():
    raise SystemExit("Error: Could not load face detector.")

camera = cv2.VideoCapture(0)
try:
    if not camera.isOpened():
        print("Error: Could not open camera.")
        raise SystemExit(1)
    while True:
        success, frame = camera.read()
        if not success or frame is None or frame.size == 0:
            print("failed to capture image")
            break
        gray_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(
            gray_frame,
            scaleFactor=1.05,
            minNeighbors=5,
            )
        for (x, y, w, h) in faces:
            cv2.rectangle(
                frame, (x, y), 
                (x + w, y + h),
                (0,255,0), 
                2
                )
            cv2.putText(
                frame, 
                "Face Detection",
                (x,y - 10),
                cv2.FONT_HERSHEY_SIMPLEX,
                 0.7,
                (0,255,0),
                2
               )
        cv2.imshow("Face Detection using python",frame) 
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
finally:
    camera.release()
    cv2.destroyAllWindows()