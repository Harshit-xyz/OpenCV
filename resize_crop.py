import cv2 as cv
img=cv.imread("C:\\Users\\DELL\\Downloads\\wallpaperflare.com_wallpaper (5).jpg")
cv.imshow("orignal image",img)
# RESIZING AN IMAGE
resized=cv.resize(img,(500,500),interpolation=cv.INTER_AREA)
# cv.imshow("resized image",resized)

# CROPPING AN IMAGE
crop=img[500:1000,1200:1400]
cv.imshow("cropped image",crop)
cv.waitKey(0)