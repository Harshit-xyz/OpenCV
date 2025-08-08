import cv2 as cv
capture=cv.VideoCapture("C:\\Users\\DELL\\Videos\\Captures\\Title 2023-10-09 22-43-33.mp4")
while True:
    isTrue,frame=capture.read()
    cv.imshow("video",frame)
    if cv.waitKey(20) & 0xFF==ord("d"):
        break
capture.release()
cv.destroyAllWindows()

