#simple open addressing hash table
class Tombstone:
    def __init__(self):
        self.rip = "Here lies a dead bit."

class HT:
    def __init__(self, n = 3, load_factor = 0.35):
        self._capacity = 2**n
        self._table = [None] * self.capacity
        self._size = 0
        self._LOAD_FACTOR = load_factor
        self._threshold = None
        self.tombstone = Tombstone()
    @property
    def capacity(self):
        return self._capacity
    @property
    def table(self):
        return self._table
    @property
    def LOAD_FACTOR(self):
        return self._LOAD_FACTOR
    @property
    def size(self):
        return self._size
    @property
    def threshold(self):
        return self.LOAD_FACTOR * self.capacity

    def probing(self, x):
        return (x**2 + x) // 2

    def __setitem__(self, key, value):
        x = 1
        h_key = hash(key)
        idx = h_key  % self.capacity
        while self.table[idx] != None and self.table[idx] != self.tombstone and self.table[idx][0] != key:
            idx = (h_key + self.probing(x)) % self.capacity
            x += 1

        self.table[idx] = (key, value)
        self._size += 1

        if self.size >= self.threshold:
            self.resize()

        return True

    def __getitem__(self, key):
        x = 1
        h_key = hash(key)
        idx = h_key % self.capacity
        if self.table[idx] == None:
            raise KeyError()
        while self.table[idx] == self.tombstone or self.table[idx][0] != key:
            idx = (h_key + self.probing(x)) % self.capacity
            x += 1
        return self.table[idx][1]

    def __delitem__(self, key):
        x = 1
        h_key = hash(key)
        idx = h_key % self.capacity
        if self.table[idx] == None:
            raise KeyError()
        while self.table[idx] == self.tombstone or self.table[idx][0] != key:
            idx = (h_key + self.probing(x)) % self.capacity
            x += 1
            if self.table[idx] == None:
                return False
        self.table[idx] = self.tombstone
        return True

    def resize(self):
        old_table = self.table
        self._capacity = 2 * self.capacity
        self._table = [None] * self.capacity
        self._size = 0
        for item in self.table:
           if item is not None and item is not self.tombstone:
              self[item[0]] = item[1]
