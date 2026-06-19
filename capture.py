import cv2
from mss import mss
import numpy as np

def grab_region(region):
    with mss() as sct:
        img = np.array(sct.grab(region))

        # BGRA -> BGR
        img = cv2.cvtColor(
            img,
            cv2.COLOR_BGRA2BGR
        )

        return img
