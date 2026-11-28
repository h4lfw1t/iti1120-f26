class Point:
    def __init__(self, xcoord: int = 0, ycoord: int = 0):
        self.x = xcoord
        self.y = ycoord

    def __repr__(self):
        return "Point(" + str(self.x) + ", " + str(self.y) + ")"

# Task 1


def riddle(x: int, p: Point):
    x = x + 7
    return x + p.x + p.y

x = 5
blank = Point(1, 2)
t = riddle(x, blank)
print(x, t, blank.x, blank.y)

# Prints "5 13 1 2"


# Task 2
a = Point(-1, 1)
b = Point(3, 3)
a = b
a.x = 1
print(a.x, a.y, b.x, b.y)

# Prints "1 3 1 3"


# Task 3

def increment_all(x: int, p: Point):
    x = x + 1
    p.x = p.x + 1
    p.y = p.y + 1

p1 = Point(1, 10)
y = 1
print(y, p1)
increment_all(y, p1)
print(y, p1)

# Prints "1 Point(1, 10)\n1 Point(2, 11)"


# Task 4

def riddle_4(a: Point, b: Point):
    a = b
    a.x = 1000
    a.y = 1000

p1 = Point(1, 2)
p2 = Point(10, 20)
print(p1, p2)
riddle_4(p1, p2)
print(p1, p2)

# Prints "Point(1, 2) Point(10, 20)\nPoint(1000, 1000) Point(10, 20)"
