class SimpleIterator:
    def __init__(self, limit):
        self.limit = limit
        self.current = 1
    
    def __iter__(self):
        return self
    
    def __next__(self):
        if self.current <= self.limit:
            result = self.current
            self.current += 1
            return result
        else:
            raise StopIteration

iterator = SimpleIterator(3)

for num in iterator:
    print(num)