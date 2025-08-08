import cv2 as cv
import numpy as np
def translate(img,x,y) :
    transMat=np.float32([[1,0,x],[0,1,y]])
    dimension=(img.shape[1],img.shape[0])
    return cv.warpAffine(img,transMat,dimension)


img=cv.imread("C:\\Users\\DELL\\Downloads\\wallpaperflare.com_wallpaper (5).jpg")
trans=translate(img,100,-200)
cv.imshow("translted img",trans)
cv.waitKey(0)
