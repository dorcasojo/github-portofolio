class Jar:
    def __init__(self, capacity=12):
        if capacity < 0:
            raise ValueError("capacity cannot be negative")
        self._capacity = capacity
        self._size = 0

    @property
    def capacity(self):
        return self._capacity

    @property
    def size(self):
        return self._size

    def deposit(self, n):
        if self._size + n > self._capacity:
            raise ValueError("too many cookies for the jar")
        self._size += n

    def withdraw(self, n):
        if n > self._size:
            raise ValueError("not enough cookies in the jar")
        self._size -= n

    def __str__(self):
        return "🍪" * self._size
