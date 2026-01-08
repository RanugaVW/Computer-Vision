import cv2

img = cv2.imread("F:/OpenCv and ML/Computer-Vision-with-Python/Computer-Vision-with-Python/DATA/00-puppy.jpg")

while True:
    cv2.imshow('Puppy',img)

    #If we waited at least 1ms: AND we'hv pressed the Esc
    if cv2.waitKey(1) & 0xFF == 27:
        break
cv2.destroyAllWindows()
