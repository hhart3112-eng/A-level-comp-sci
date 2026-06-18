class square():
    def __init__(self, side_length):
        self.side_length = side_length

    def area(self):
        return self.side_length ** 2

    def perimeter(self):
        return 4 * self.side_length
    
class rectangle (square):
    def __init__(self, side_width, side_length):
        self.width = side_width
        self.length = side_length

    def area(self):
        return self.width * self.length
    
    def perimeter(self):
        return 2 * (self.width + self.length)