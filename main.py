import cv2
import Functions.Frames as Frames   # <--- import whole module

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
M, size = Frames.get_perspective_matrix(src_pts, width=1200, height=600)

# Step 3: warp one frame
warped = Frames.warp_frame(frame, M, size)

# Step 4: show with matplotlib
import matplotlib.pyplot as plt
plt.subplot(1, 2, 1)
plt.imshow(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
plt.title("Original")

plt.subplot(1, 2, 2)
plt.imshow(cv2.cvtColor(warped, cv2.COLOR_BGR2RGB))
plt.title("Warped")
plt.show()