import threading


class ConcurrentDict:
    def __init__(self):
        self._lock = threading.Lock()
        self._data = {}

    def get(self, key):
        with self._lock:
            return self._data.get(key)

    def set(self, key, value):
        with self._lock:
            self._data[key] = value

    def delete(self, key):
        with self._lock:
            if key in self._data:
                del self._data[key]

    def items(self):
        with self._lock:
            return list(self._data.items())  # snapshot

    def values(self):
        with self._lock:
            return list(self._data.values())

    def contains(self, key) -> bool:
        with self._lock:
            return key in self._data

