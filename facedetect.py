import cv2
face_cascade=cv2.CascadeClassifier("haarcascade_frontalface_default.xml")
cap=cv2.VideoCapture(0)

while True:
    ret,frame=cap.read()
    frame=cv2.cvtColor(frame,0)
    detections=face_cascade.detectMultiScale(frame)
    if(len(detections)>1):
        (x,y,w,h) = detections[0]
        frame=cv2.rectangle(frame,(x,y),(x+w,y+h),(0,255,0),2)
    cv2.imshow("frame",frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break
cap.release()
cv2.destroyAllWindows()
