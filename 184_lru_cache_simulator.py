"""
Project 184: LRU (Least Recently Used) Cache Simulator
Concepts: collections.OrderedDict, cache eviction, hit/miss tracking.
"""
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity=3):
        self.capacity = capacity
        self.cache = OrderedDict()

    def get(self, key):
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)
        return self.cache[key]

    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        if len(self.cache) > self.capacity:
            oldest = next(iter(self.cache))
            print(f"Cache full! Evicting LRU key: {oldest}")
            self.cache.popitem(last=False)

def main():
    print("=== LRU CACHE DEMONSTRATOR ===")
    cache = LRUCache(capacity=3)
    print("Adding A=1, B=2, C=3")
    cache.put("A", 1)
    cache.put("B", 2)
    cache.put("C", 3)
    print("Accessing A (moves A to most recent):", cache.get("A"))
    print("Adding D=4 (should evict B):")
    cache.put("D", 4)
    print("Cache state:", list(cache.cache.keys()))

if __name__ == "__main__":
    main()
