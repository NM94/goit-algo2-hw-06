import mmh3

class BloomFilter:
    def __init__(self, size=1000, hashes=3):
        self.size, self.hashes = size, hashes
        self.bit_array = [0] * size

    def _positions(self, item):
        item = str(item)
        return [(abs(mmh3.hash(item, seed=i)) % self.size) for i in range(self.hashes)]

    def add(self, item):
        if not item or not isinstance(item, str): return
        for p in self._positions(item):
            self.bit_array[p] = 1

    def __contains__(self, item):
        if not item or not isinstance(item, str): return False
        return all(self.bit_array[p] for p in self._positions(item))

def check_password_uniqueness(bloom, passwords):
    res = {}
    for p in passwords:
        if not isinstance(p, str) or not p:
            res[p] = "некоректний пароль"
        elif p in bloom:
            res[p] = "вже використаний"
        else:
            bloom.add(p)
            res[p] = "унікальний"
    return res


if __name__ == "__main__": 
    bloom = BloomFilter(1000, 3) 
    for p in ["password123", "admin123", "qwerty123"]: 
        bloom.add(p) 

results = check_password_uniqueness(bloom, ["password123", "newpassword", "admin123", "guest"]) 
for p, s in results.items(): 
    print(f"Пароль '{p}' – {s}.")