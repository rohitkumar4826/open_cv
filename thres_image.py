import cv2

image = cv2.imread("enhanced_sketch.jpg",cv2.IMREAD_GRAYSCALE)

if image is None:
    print("Error: Could not load the image.")
else:
    _, thres_image = cv2.threshold(image, 127, 255, cv2.THRESH_BINARY)
    cv2.imshow("thresold image", thres_image)
    cv2.imshow("original image", image)
    if cv2.waitKey(0) & 0xFF == ord('q'):
        print("Quitting......")
        
cv2.destroyAllWindows()