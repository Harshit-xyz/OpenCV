import cv2 as cv
img=cv.imread("C:\\Users\\DELL\\Downloads\\wallpaperflare.com_wallpaper (5).jpg")
cv.imshow("orignal image",img)
gray=cv.cvtColor(img,cv.COLOR_BGR2GRAY)
cv.imshow("greyscale image",gray)
cv.waitKey(0)