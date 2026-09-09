"""
Handles video stream capture from external cameras or CCTV feeds.
"""
import cv2

class Camera:
    def __init__(self, source=0):
        """
        Initialize the camera feed.
        :param source: 0 for default webcam or an RTSP/HTTP URL for IP cameras.
        """
        self.cap = cv2.VideoCapture(source)
        if not self.cap.isOpened():
            print(f"[ERROR] Unable to open video source: {source}")

    def get_frame(self):
        """
        Reads the current frame from the camera.
        :return: (success_boolean, frame_array)
        """
        ret, frame = self.cap.read()
        return ret, frame

    def release(self):
        """Releases the camera hardware resources."""
        self.cap.release()