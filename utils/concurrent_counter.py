import threading


class ConcurrentCounter:

    def __init__(self, initial_value: int):
        self.value = initial_value
        self.lock = threading.Lock()

    def get(self) -> int:
        with self.lock:
            return self.value

    def increment_and_get(self, increment: int = 1) -> int:
        with self.lock:
            self.value = self.value + increment
            return self.value

    def decrement_and_get(self, decrement: int) -> int:
        with self.lock:
            self.value = self.value - decrement
            return self.value

    def set(self, value: int) -> int:
        with self.lock:
            self.value = value
            return self.value
