import time
import random
import string


class HashTable:
    def __init__(self, size=100):
        self.size = size
        self.table = [None] * size
        self.count = 0
        self.DELETED = object()

    def hash_function(self, key):
        total = 0
        for c in str(key):
            total += ord(c)
        return total % self.size

    def quadratic_probe(self, key, i):
        h = self.hash_function(key)
        return (h + i * i) % self.size

    def insert(self, key, value):
        if self.load_factor() > 0.7:
            self.resize()

        for attempt in range(self.size):
            index = self.quadratic_probe(key, attempt)

            if self.table[index] is None or self.table[index] == self.DELETED:
                self.table[index] = (key, value)
                self.count += 1
                return True
            elif self.table[index] != self.DELETED and self.table[index][0] == key:
                self.table[index] = (key, value)
                return True
        return False

    def get(self, key):
        for attempt in range(self.size):
            index = self.quadratic_probe(key, attempt)

            if self.table[index] is None:
                return None
            if self.table[index] == self.DELETED:
                continue
            if self.table[index][0] == key:
                return self.table[index][1]
        return None

    def delete(self, key):
        for attempt in range(self.size):
            index = self.quadratic_probe(key, attempt)

            if self.table[index] is None:
                return False
            if self.table[index] == self.DELETED:
                continue
            if self.table[index][0] == key:
                self.table[index] = self.DELETED
                self.count -= 1
                return True
        return False

    def load_factor(self):
        return self.count / self.size

    def resize(self):
        old_table = self.table
        old_size = self.size

        self.size = self._next_prime(old_size * 2)
        self.table = [None] * self.size
        self.count = 0

        for item in old_table:
            if item is not None and item != self.DELETED:
                key, value = item
                self.insert(key, value)

    def _next_prime(self, n):
        def is_prime(num):
            if num < 2:
                return False
            for i in range(2, int(num ** 0.5) + 1):
                if num % i == 0:
                    return False
            return True

        while not is_prime(n):
            n += 1
        return n


def test_performance():
    sizes = [100, 200, 500, 1000]

    print("Размер\tВставка(сек)\tПоиск(сек)\tLoad Factor")
    print("-" * 50)

    for size in sizes:
        ht = HashTable(size)

        data = []
        for _ in range(size):
            key = ''.join(random.choices(string.ascii_letters, k=8))
            value = random.randint(1, 1000)
            data.append((key, value))

        start = time.time()
        for key, value in data:
            ht.insert(key, value)
        insert_t = time.time() - start

        start = time.time()
        for key, _ in data:
            ht.get(key)
        search_t = time.time() - start

        print(f"{size}\t{insert_t:.4f}\t\t{search_t:.4f}\t\t{ht.load_factor():.2f}")


if __name__ == "__main__":
    ht = HashTable(100)

    ht.insert("apple", 5)
    ht.insert("banana", 10)
    ht.insert("cherry", 15)

    print(ht.get("apple"))
    print(ht.get("banana"))
    print(ht.get("grape"))

    ht.insert("apple", 100)
    print(ht.get("apple"))

    ht.delete("banana")
    print(ht.get("banana"))

    print(ht.load_factor())

    random_data = []
    for _ in range(1000):
        key = ''.join(random.choices(string.ascii_letters, k=6))
        value = random.randint(1, 10000)
        random_data.append((key, value))

    ht2 = HashTable(100)

    start = time.time()
    for key, value in random_data:
        ht2.insert(key, value)
    print(f"\nВставка 1000 элементов: {time.time() - start:.4f} сек")

    start = time.time()
    for key, _ in random_data:
        ht2.get(key)
    print(f"Поиск 1000 элементов: {time.time() - start:.4f} сек")

    print(f"Коэффициент заполнения: {ht2.load_factor():.2f}")

    print("\n" + "=" * 50)
    test_performance()