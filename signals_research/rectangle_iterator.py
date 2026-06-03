class Rectangle:

    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width

    def __iter__(self):
        self._index = 0
        return self

    def __next__(self):

        if self._index == 0:
            self._index += 1
            return {"length": self.length}
        
        elif self._index == 1:
            self._index += 1
            return {"width": self.width}
        
        else:
            raise StopIteration

if __name__ == "__main__":
    print("----Running Question 4 Verification loop----")

    rect = Rectangle(length=45, width=15)

    for dimension in rect:
        print(dimension, "dimensions")