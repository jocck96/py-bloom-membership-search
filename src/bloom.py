import hashlib
import math

class BloomFilter:
    def __init__(self, capacity=1000, fp_rate=0.05):
        self.capacity = capacity
        self.fp_rate = fp_rate
        self.size = int(- (capacity * math.log(fp_rate)) / (math.log(2) ** 2))
        self.hash_count = int((self.size / capacity) * math.log(2))
        self.bit_array = [0] * self.size

    def _hashes(self, item):
        res = []
        for i in range(self.hash_count):
            h = hashlib.sha256(f"{item}:{i}".encode()).hexdigest()
            res.append(int(h, 16) % self.size)
        return res

    def add(self, item):
        for index in self._hashes(item):
            self.bit_array[index] = 1

    def contains(self, item):
        for index in self._hashes(item):
            if self.bit_array[index] == 0:
                return False
        return True

if __name__ == "__main__":
    bf = BloomFilter(100, 0.05)
    bf.add("apple")
    print("Contains apple:", bf.contains("apple"))
    print("Contains orange:", bf.contains("orange"))
