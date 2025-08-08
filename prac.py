import cv2 as cv
def resize(frame,scale=0.75):
    return cv.resize(frame,(0,0),fx=scale,fy=scale)
    
cap=cv.VideoCapture(0)
while True:
    ret,frame=cap.read()
    cv.imshow('orignal video',frame)
    resized_frame=resize(frame)
    cv.imshow('scaled video',resized_frame)
    if cv.waitKey(20)&0xFF ==ord('d'):
        break
cap.release()
cv.destroyAllWindows()

    
    