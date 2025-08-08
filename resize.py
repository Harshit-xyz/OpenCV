import cv2 as cv
def rescale_frame(frame,scale=0.20):
    width=int(frame.shape[1]*scale)
    hieght=int(frame.shape[0]*scale)
    dimensions=(width,hieght)
    return cv.resize(frame,dimensions,interpolation =cv.INTER_AREA) 


capture=cv.VideoCapture("C:\\Users\\DELL\\Videos\\Captures\\Title 2023-10-09 22-43-33.mp4")
while True:
    isTrue,frame=capture.read() 
    frame_resized=rescale_frame(frame )
    cv.imshow("video",frame)
    cv.imshow("video resized",frame_resized)
    if cv.waitKey(20) & 0xFF==ord("d"):
        break
capture.release()
cv.destroyAllWindows()
