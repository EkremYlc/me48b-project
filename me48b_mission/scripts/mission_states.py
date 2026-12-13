"""Decides what the robot does next: explore, check once more, go home. No ROS in here (test/test_mission_states.py)."""

EXPLORE, RETURN, DONE, FAILED = "EXPLORE", "RETURN", "DONE", "FAILED"


class Mission:
    """Ask `step` regularly; it returns the order to carry out now, or None.

    Orders: "explore" (start exploring, or start it again), "home" (stop exploring and drive to the start).
    """

    def __init__(self, time_limit, checks=1, home_tries=3):
        self.time_limit = time_limit    # s; then the robot turns back even if something is left to explore
        self.checks = checks            # how often to start again after "nothing left": unreachable places get a 2nd chance
        self.home_tries = home_tries
        self.state, self.reason, self.start = None, "", None

    def step(self, now, nothing_left=False, home=None):
        """nothing_left: exploring has ended. home: True (arrived), False (gave up) or None (on the way)."""
        if self.state is None:
            self.state, self.start = EXPLORE, now
            return "explore"
        if self.state == EXPLORE:
            if now - self.start >= self.time_limit:
                return self._go_home("time is up")
            if nothing_left and self.checks > 0:
                self.checks -= 1
                return "explore"
            if nothing_left:
                return self._go_home("nothing left to explore")
        elif self.state == RETURN and home is not None:
            if home:
                self.state = DONE
            elif self.home_tries > 0:
                self.home_tries -= 1
                return "home"
            else:
                self.state = FAILED
        return None

    def _go_home(self, reason):
        self.state, self.reason = RETURN, reason
        self.home_tries -= 1
        return "home"
