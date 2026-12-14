"""Limits how fast the robot may drive while it turns. No ROS in here (test/test_turn_filter.py).

Reason: driving and turning at once makes the skid-steer Husky slide, and the odometry and the map suffer: the mean
victim error was 0.40 m with curves and 0.08 m with turning on the spot (docs/experiments, D-13 and D-15).
"""


def limit(forward, turn, free=0.1, stop=0.3):
    """(forward, turn) with the forward speed unchanged up to `free` rad/s, zero from `stop` rad/s, linear between."""
    share = (stop - abs(turn)) / (stop - free)
    return forward * max(0.0, min(1.0, share)), turn
