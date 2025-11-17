"""Simple ticketer for demo/UI purposes."""
import threading
import time

class Ticketer:
    def __init__(self):
        self._lock = threading.Lock()
        self._n = 0

    def next_ticket(self) -> str:
        """Return a simple incrementing ticket with timestamp."""
        with self._lock:
            self._n += 1
            ticket = f"T-{int(time.time())}-{self._n}"
        return ticket
