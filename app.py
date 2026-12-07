import cv2


def detect_motion(previous_gray, current_gray):
    difference = cv2.absdiff(previous_gray, current_gray)
    _, mask = cv2.threshold(difference, 25, 255, cv2.THRESH_BINARY)
    mask = cv2.dilate(mask, None, iterations=2)
    contours, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    return [
        cv2.boundingRect(contour)
        for contour in contours
        if cv2.contourArea(contour) >= 500
    ]


def main():
    window_name = "Webcam Motion Detector"
    camera = cv2.VideoCapture(0)
    previous_gray = None
    try:
        if not camera.isOpened():
            raise SystemExit("Could not open the default webcam.")

        while True:
            ok, frame = camera.read()
            if not ok:
                raise SystemExit("Could not read a frame from the webcam.")

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, (5, 5), 0)
            if previous_gray is not None:
                for x, y, width, height in detect_motion(previous_gray, gray):
                    cv2.rectangle(
                        frame,
                        (x, y),
                        (x + width - 1, y + height - 1),
                        (0, 255, 0),
                        2,
                    )
            previous_gray = gray

            cv2.imshow(window_name, frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
            if cv2.getWindowProperty(window_name, cv2.WND_PROP_VISIBLE) < 1:
                break
    finally:
        camera.release()
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
