import argparse

import cv2

MOTION_THRESHOLD = 25
MIN_CONTOUR_AREA = 500
DILATION_ITERATIONS = 2
BLUR_KERNEL_SIZE = (5, 5)
VERSION = "1.0.0"


def positive_int(value):
    number = int(value)
    if number <= 0:
        raise argparse.ArgumentTypeError("must be greater than zero")
    return number

def non_negative_int(value):
    number = int(value)
    if number < 0:
        raise argparse.ArgumentTypeError("must be zero or greater")
    return number


def detect_motion(
    previous_gray,
    current_gray,
    threshold=MOTION_THRESHOLD,
    min_contour_area=MIN_CONTOUR_AREA,
):
    difference = cv2.absdiff(previous_gray, current_gray)
    _, mask = cv2.threshold(difference, threshold, 255, cv2.THRESH_BINARY)
    mask = cv2.dilate(mask, None, iterations=DILATION_ITERATIONS)
    contours, _ = cv2.findContours(
        mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )
    return [
        cv2.boundingRect(contour)
        for contour in contours
        if cv2.contourArea(contour) >= min_contour_area
    ]


def main(
    camera_index=0,
    threshold=MOTION_THRESHOLD,
    min_contour_area=MIN_CONTOUR_AREA,
    width=None,
    height=None,
    show_boxes=True,
    show_status=True,
):
    window_name = "Webcam Motion Detector"
    camera = cv2.VideoCapture(camera_index)
    if width is not None:
        camera.set(cv2.CAP_PROP_FRAME_WIDTH, width)
    if height is not None:
        camera.set(cv2.CAP_PROP_FRAME_HEIGHT, height)
    previous_gray = None
    try:
        if not camera.isOpened():
            raise SystemExit(f"Could not open webcam {camera_index}.")

        while True:
            ok, frame = camera.read()
            if not ok:
                raise SystemExit("Could not read a frame from the webcam.")

            gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
            gray = cv2.GaussianBlur(gray, BLUR_KERNEL_SIZE, 0)
            motion_regions = []
            if previous_gray is not None:
                motion_regions = detect_motion(
                    previous_gray,
                    gray,
                    threshold=threshold,
                    min_contour_area=min_contour_area,
                )
                if show_boxes:
                    for x, y, width, height in motion_regions:
                        cv2.rectangle(
                            frame,
                            (x, y),
                            (x + width - 1, y + height - 1),
                            (0, 255, 0),
                            2,
                        )
            status = "Motion detected" if motion_regions else "No motion"
            cv2.putText(
                frame,
                status,
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.8,
                (0, 255, 0) if motion_regions else (255, 255, 255),
                2,
            )
            if show_status:
                status = "Motion detected" if motion_regions else "No motion"
                cv2.putText(
                    frame,
                    status,
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX,
                    0.8,
                    (0, 255, 0) if motion_regions else (255, 255, 255),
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
    parser = argparse.ArgumentParser(description="Detect motion from a webcam.")
    parser.add_argument(
        "--version", action="version", version=f"Webcam Motion Detector {VERSION}"
    )
    parser.add_argument(
        "--no-boxes", action="store_true", help="hide motion rectangles"
    )
    parser.add_argument(
        "--no-status",
        action="store_true",
        help="hide the motion status label in the preview",
    )
    parser.add_argument(
        "--camera",
        type=non_negative_int,
        default=0,
        help="camera device index (default: 0)",
    )
    parser.add_argument(
        "--threshold",
        type=non_negative_int,
        default=MOTION_THRESHOLD,
        help="pixel difference required for motion (default: 25)",
    )
    parser.add_argument(
        "--min-area",
        type=non_negative_int,
        default=MIN_CONTOUR_AREA,
        help="minimum changed area in pixels (default: 500)",
    )
    parser.add_argument(
        "--width", type=positive_int, help="requested frame width in pixels"
    )
    parser.add_argument(
        "--height", type=positive_int, help="requested frame height in pixels"
    )
    arguments = parser.parse_args()
    main(
        camera_index=arguments.camera,
        threshold=arguments.threshold,
        min_contour_area=arguments.min_area,
        width=arguments.width,
        height=arguments.height,
        show_boxes=not arguments.no_boxes,
        show_status=not arguments.no_status,
    )
