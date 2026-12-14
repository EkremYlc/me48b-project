"""How far is the robot leaning, from the orientation that the IMU gives? No ROS in here (test/test_level.py)."""
import math


def up(x, y, z, w):
    """The direction of "up", seen by a sensor with this orientation (quaternion)."""
    return 2 * (x * z - w * y), 2 * (y * z + w * x), 1 - 2 * (x * x + y * y)


def angle(a, b):
    """Degrees between two unit vectors."""
    return math.degrees(math.acos(max(-1.0, min(1.0, sum(p * q for p, q in zip(a, b))))))
