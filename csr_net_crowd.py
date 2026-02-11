import torch
import cv2
import numpy as np
from scipy.ndimage import gaussian_filter

# Load model
model = torch.load("csrnet_shanghaitechA.pth", map_location="cpu")
model.eval()

# Load image
image = cv2.imread("crowd.jpg")
image_rgb = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
image_rgb = image_rgb / 255.0

# Convert to tensor
img_tensor = torch.from_numpy(image_rgb).permute(2, 0, 1).unsqueeze(0).float()

# Inference
with torch.no_grad():
    density_map = model(img_tensor)

# Convert to numpy
density_map = density_map.squeeze().cpu().numpy()

# Smooth density map
density_map = gaussian_filter(density_map, sigma=1)

# Count people
count = int(np.sum(density_map))

print("Estimated Crowd Count:", count)
