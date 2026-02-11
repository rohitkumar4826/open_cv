import cv2 
import numpy as np
image = cv2.imread("enhanced_sketch.jpg")
sharpen_kernel = np.array(
    [[0,-1,0],
     [-1,5,-1],
    [0,-1,0]]
)
if image is None:
    print("Error: Could not load the image.")
else:
    sharpened_iamge= cv2.filter2D(image, -1, sharpen_kernel)
    # cv2.imshow("sharpened image", sharpened_iamge)
    # cv2.imshow("original image", image)
    cv2.imshow("sharpened_image", sharpened_iamge)
    if cv2.waitKey(0) & 0xFF == ord('q'):
        print("Quitting......")
        
cv2.destroyAllWindows()