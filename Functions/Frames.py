import cv2
import numpy as np
import matplotlib.pyplot as plt

def select_corners(frame):
    """Let the user click 4 corners on the frame. Returns np.float32 array."""
    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    fig, ax = plt.subplots()
    ax.imshow(frame_rgb)
    ax.set_title("Click 4 corners: TL, TR, BR, BL")

    coords = []

    def onclick(event):
        if event.xdata is not None and event.ydata is not None:
            coords.append((event.xdata, event.ydata))
            ax.plot(event.xdata, event.ydata, 'ro')
            fig.canvas.draw()
            if len(coords) == 4:
                plt.close()

    cid = fig.canvas.mpl_connect('button_press_event', onclick)
    plt.show()

    return np.float32(coords)


def get_perspective_matrix(src_pts, width=1920, height=960):
    """Compute perspective transform matrix given source points."""
    dst_pts = np.float32([[0, 0], [width, 0], [width, height], [0, height]])
    M = cv2.getPerspectiveTransform(src_pts, dst_pts)
    return M, (width, height)


def warp_frame(frame, M, size):
    """Warp a single frame using the given transform matrix M."""
    width, height = size
    warped = cv2.warpPerspective(frame, M, (width, height))
    return warped