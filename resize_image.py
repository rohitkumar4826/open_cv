import cv2

image= cv2.imread("hero_illustration.png")

if image is None:
    print("Error: Could not load the image.")
else:
    rsized_image= cv2.resize(image, (300,300))
    
cv2.imwrite("resized_image.png",rsized_image)
cv2.imshow("resized image",rsized_image)
cv2.imshow("original image", image)
cv2.waitKey(0)
cv2.destroyAllWindows()