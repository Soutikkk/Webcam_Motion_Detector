import argparse
import unittest

import numpy as np

from app import VERSION, detect_motion, non_negative_int, positive_int


class DetectMotionTests(unittest.TestCase):
    def test_identical_frames_have_no_motion(self):
        frame = np.zeros((100, 100), dtype=np.uint8)

        self.assertEqual(detect_motion(frame, frame), [])

    def test_large_changed_region_is_detected(self):
        previous = np.zeros((100, 100), dtype=np.uint8)
        current = previous.copy()
        current[20:60, 30:70] = 255

        self.assertEqual(detect_motion(previous, current), [(28, 18, 44, 44)])

    def test_minimum_area_filters_small_changes(self):
        previous = np.zeros((100, 100), dtype=np.uint8)
        current = previous.copy()
        current[10:12, 10:12] = 255

        self.assertEqual(detect_motion(previous, current), [])

    def test_cli_numeric_values_cannot_be_negative(self):
        self.assertEqual(non_negative_int("0"), 0)

    def test_resolution_must_be_positive(self):
        self.assertEqual(positive_int("720"), 720)
        with self.assertRaises(argparse.ArgumentTypeError):
            positive_int("0")

    def test_camera_index_must_be_non_negative(self):
        self.assertEqual(non_negative_int("2"), 2)
        with self.assertRaises(argparse.ArgumentTypeError):
            non_negative_int("-1")

    def test_version_is_defined(self):
        self.assertEqual(VERSION, "1.0.0")


if __name__ == "__main__":
    unittest.main()
