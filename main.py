import cv2
import Functions.Frames as Frames   # <--- import whole module
import numpy as np

# Input video
input_path = "/Users/kevinkuei/Desktop/Snooker_Tool/Data/BestEscape.mov"

cap = cv2.VideoCapture(input_path)
ret, frame = cap.read()
cap.release()

if not ret:
    raise Exception("Failed to read video frame")

# Step 1: select corners from first frame
src_pts = Frames.select_corners(frame)

# Step 2: compute perspective transform
M, size = Frames.get_perspective_matrix(src_pts, width=960, height=1920)

# Step 3: warp one frame
warped = Frames.warp_frame(frame, M, size)

# --- Convert to grayscale for detection ---
gray = cv2.cvtColor(warped, cv2.COLOR_BGR2GRAY)

# --- Blur to reduce shadows/reflections ---
blurred = cv2.GaussianBlur(gray, (9, 9), 2)

ball_diameter_ft = 2.0625 / 12   # snooker ball diameter in feet (~2 1/16 inches)
table_length_ft = 12
frame_height_px = 1920   # height of warped frame in pixels
ball_radius_px = (ball_diameter_ft / table_length_ft) * frame_height_px / 2
## radius is roughly 13 pixels in warped frame

# --- Detect circles (balls) using HoughCircles ---
circles = cv2.HoughCircles(
    blurred,
    cv2.HOUGH_GRADIENT,
    dp=1,
    minDist=20,
    param1=30,
    param2=20,
    minRadius=10,    # approximate radius in warped frame
    maxRadius=30    # approximate radius in warped frame
)


if circles is None:
    print("No circles detected!")
else:
    print(f"Detected {len(circles[0])} circles")

# --- Draw detected circles ---
if circles is not None:
    circles = np.uint16(np.around(circles))
    for x, y, r in circles[0, :]:
        cv2.circle(warped, (x, y), r, (0, 255, 0), 2)
        cv2.circle(warped, (x, y), 2, (0, 0, 255), 3)

cv2.imshow("Warped + Detected Balls", warped)
cv2.waitKey(0)
cv2.destroyAllWindows() 


# # Step 4: show with matplotlib
# import matplotlib.pyplot as plt
# plt.subplot(1, 2, 1)
# plt.imshow(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
# plt.title("Original")

# plt.subplot(1, 2, 2)
# plt.imshow(cv2.cvtColor(warped, cv2.COLOR_BGR2RGB))
# plt.title("Warped")
# plt.show()