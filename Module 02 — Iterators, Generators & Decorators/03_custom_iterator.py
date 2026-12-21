class NumberIterator:

    def __init__(self, current, end):
        self.current = current
        self.end = end

    def __iter__(self):
        return self

    def __next__(self):

        if self.current >= self.end:
            raise StopIteration

        value = self.current
        self.current += 1

        return value

numbers = NumberIterator(1,4)
for number in numbers:
    print(number)