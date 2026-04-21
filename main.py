class CacheSystem:
    def __init__(self, max_size):
        self.max_size = max_size
        self.cache = {}
        self.order = []

    def get(self, key):
        if key in self.cache:
            self.order.remove(key)
            self.order.append(key)
            return self.cache[key]
        else:
            return None

    def set(self, key, value):
        if key in self.cache:
            self.cache[key] = value
            self.order.remove(key)
            self.order.append(key)
        else:
            if len(self.cache) >= self.max_size:
                oldest_key = self.order.pop(0)
                del self.cache[oldest_key]
            self.cache[key] = value
            self.order.append(key)

    def delete(self, key):
        if key in self.cache:
            del self.cache[key]
            self.order.remove(key)

    def clear(self):
        self.cache = {}
        self.order = []

    def size(self):
        return len(self.cache)

    def keys(self):
        return self.order

    def values(self):
        return [self.cache[key] for key in self.order]

class TestCacheSystem:
    def __init__(self):
        self.cache = CacheSystem(5)

    def test_get(self):
        self.cache.set('key1', 'value1')
        self.cache.set('key2', 'value2')
        print(self.cache.get('key1'))  # value1
        print(self.cache.get('key2'))  # value2
        print(self.cache.get('key3'))  # None

    def test_set(self):
        self.cache.set('key1', 'value1')
        self.cache.set('key2', 'value2')
        print(self.cache.keys())  # ['key1', 'key2']
        print(self.cache.values())  # ['value1', 'value2']

    def test_delete(self):
        self.cache.set('key1', 'value1')
        self.cache.set('key2', 'value2')
        self.cache.delete('key1')
        print(self.cache.keys())  # ['key2']
        print(self.cache.values())  # ['value2']

    def test_clear(self):
        self.cache.set('key1', 'value1')
        self.cache.set('key2', 'value2')
        self.cache.clear()
        print(self.cache.keys())  # []
        print(self.cache.values())  # []

    def test_size(self):
        self.cache.set('key1', 'value1')
        self.cache.set('key2', 'value2')
        print(self.cache.size())  # 2

test = TestCacheSystem()
test.test_get()
test.test_set()
test.test_delete()
test.test_clear()
test.test_size()