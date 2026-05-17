import cv2
import numpy as np
import argparse

# Argument parser
ap = argparse.ArgumentParser()
ap.add_argument("-i", "--image", required=True,
                help="Path to image")
args = vars(ap.parse_args())

# Read image
image = cv2.imread(args["image"])

# Resize image
image = cv2.resize(image, (700, 500))

# Convert to HSV
hsv = cv2.cvtColor(image, cv2.COLOR_BGR2HSV)

# Mouse click event
def show_color(event, x, y, flags, param):
    if event == cv2.EVENT_LBUTTONDOWN:
        b, g, r = image[y, x]
        print(f"RGB Value: R={r}, G={g}, B={b}")

        # Create color box
        color_box = np.zeros((100, 300, 3), np.uint8)
        color_box[:] = [b, g, r]

        cv2.putText(color_box,
                    f"R={r} G={g} B={b}",
                    (10, 50),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.7,
                    (255, 255, 255),
                    2)

        cv2.imshow("Detected Color", color_box)

# Create window
cv2.namedWindow("Image")
cv2.setMouseCallback("Image", show_color)

while True:
    cv2.imshow("Image", image)

    key = cv2.waitKey(1)

    # Press ESC to exit
    if key == 27:
        break

cv2.destroyAllWindows()