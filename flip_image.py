import cv2

image = cv2.imread("hero_illustration.png")

if image is None:
    print("error")
else:
    flipped_image1 = cv2.flip(image, 1)
    flipped_image2= cv2.flip(image,0)
    flipped_image3= cv2.flip(image,-1)
    
cv2.imshow("flipped image 1", flipped_image1)
cv2.imshow("flipped image 2", flipped_image2)
cv2.imshow("flipped image 3", flipped_image3)
cv2.imshow("original image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()