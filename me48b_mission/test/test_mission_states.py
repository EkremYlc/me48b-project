#!/usr/bin/env python3
"""python3 me48b_mission/test/test_mission_states.py"""
import os
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
from mission_states import DONE, EXPLORE, FAILED, RETURN, Mission     # noqa: E402

m = Mission(time_limit=100, checks=1)
assert m.step(0) == "explore" and m.state == EXPLORE
assert m.step(10) is None
assert m.step(20, nothing_left=True) == "explore"                           # checks once more
assert m.step(30) is None and m.state == EXPLORE
assert m.step(40, nothing_left=True) == "home" and m.state == RETURN
assert m.step(50) is None
assert m.step(60, home=True) is None and m.state == DONE
assert m.step(70) is None and m.state == DONE

m = Mission(time_limit=100)
m.step(0)
assert m.step(99) is None
assert m.step(100) == "home" and m.reason == "time is up"

m = Mission(time_limit=100, checks=0, home_tries=3)
m.step(0)
assert m.step(1, nothing_left=True) == "home"
assert m.step(2, home=False) == "home" and m.step(3, home=False) == "home"   # three tries in total
assert m.step(4, home=False) is None and m.state == FAILED
print("OK")
