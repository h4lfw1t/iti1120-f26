class Point:
    "class that represents a point in the plane"

    def __init__(self, xcoord=0, ycoord=0):
        """ (Point,number, number) -> None
        initialize point coordinates to (xcoord, ycoord)"""
        self.x = xcoord
        self.y = ycoord

    def setx(self, xcoord):
        """ (Point,number)->None
        Sets x coordinate of point to xcoord"""
        self.x = xcoord

    def sety(self, ycoord):
        """ (Point,number)->None
        Sets y coordinate of point to ycoord"""
        self.y = ycoord

    def get(self):
        """(Point)->tuple
        Returns a tuple with x and y coordinates of the point"""
        return (self.x, self.y)

    def move(self, dx, dy):
        """(Point,number,number)->None
        changes the x and y coordinates by dx and dy"""
        self.x += dx
        self.y += dy

    def __eq__(self, other):
        """(Point,Point)->bool
        Returns True if self and other have the same coordinates"""
        return self.x == other.x and self.y == other.y
    def __repr__(self):
        """(Point)->str
        Returns canonical string representation Point(x, y)"""
        return 'Point('+str(self.x)+','+str(self.y)+')'
    def __str__(self):
        """(Point)->str
        Returns nice string representation Point(x, y).
        In this case we chose the same representation as in __repr__"""
        return 'Point('+str(self.x)+','+str(self.y)+')'

class Rectangle:
    "class that represents a rectangle in the plane"

    def __init__(self, point1: Point, point2: Point, color: str):
        """
        Initialize a rectangle with two points and a color.

        :param point1: The first point of the rectangle.
        :param point2: The second point of the rectangle.
        :param color: The color of the rectangle.
        """
        self.point1 = point1
        self.point2 = point2
        self.color = color

    def get_color(self) -> str:
        """
        Get the color of the rectangle.

        :return: The color of the rectangle.
        :rtype: str
        """
        return self.color

    def get_bottom_left(self) -> Point:
        """
        Get the bottom-left point of the rectangle.

        :return: The bottom-left point of the rectangle.
        :rtype: Point
        """
        return Point(min(self.point1.x, self.point2.x), min(self.point1.y, self.point2.y))

    def get_top_right(self) -> Point:
        """
        Get the top-right point of the rectangle.

        :return: The top-right point of the rectangle.
        :rtype: Point
        """
        return Point(max(self.point1.x, self.point2.x), max(self.point1.y, self.point2.y))

    def reset_color(self, new_color: str):
        """
        Reset the color of the rectangle.

        :param new_color: The new color to set for the rectangle.
        :type new_color: str
        """
        self.color = new_color

    def get_perimeter(self) -> float:
        """
        Calculate the perimeter of the rectangle.

        :return: The perimeter of the rectangle.
        :rtype: float
        """
        width = abs(self.point2.x - self.point1.x)
        height = abs(self.point2.y - self.point1.y)
        return 2 * (width + height)

    def get_area(self) -> float:
        """
        Calculate the area of the rectangle.

        :return: The area of the rectangle.
        :rtype: float
        """
        width = abs(self.point2.x - self.point1.x)
        height = abs(self.point2.y - self.point1.y)
        return width * height

    def move(self, dx: float, dy: float):
        """
        Move the rectangle by a specified amount in the x and y directions.

        :param dx: The amount to move in the x direction.
        :type dx: float
        :param dy: The amount to move in the y direction.
        :type dy: float
        """
        self.point1.move(dx, dy)
        self.point2.move(dx, dy)

    def intersects(self, other: "Rectangle") -> bool:
        """
        Check if this rectangle intersects with another rectangle.

        :param other: The other rectangle to check for intersection.
        :type other: Rectangle
        :return: True if the rectangles intersect, False otherwise.
        :rtype: bool
        """
        return not (self.get_top_right().x < other.get_bottom_left().x or
                    self.get_bottom_left().x > other.get_top_right().x or
                    self.get_top_right().y < other.get_bottom_left().y or
                    self.get_bottom_left().y > other.get_top_right().y)

    def contains(self, x: int | float, y: int | float) -> bool:
        """
        Check if a point (x, y) is contained within the rectangle.

        :param x: The x-coordinate of the point.
        :type x: int or float
        :param y: The y-coordinate of the point.
        :type y: int or float
        :return: True if the point is contained within the rectangle, False otherwise.
        :rtype: bool
        """
        return (self.get_bottom_left().x <= x <= self.get_top_right().x and
                self.get_bottom_left().y <= y <= self.get_top_right().y)

    def __eq__(self, other: object) -> bool:
        """
        Check if two rectangles are equal based on their points and color.

        :param other: The other rectangle to compare with.
        :type other: Rectangle
        :return: True if the rectangles are equal, False otherwise.
        :rtype: bool
        """
        if not isinstance(other, Rectangle):
            return NotImplemented
        return self.point1 == other.point1 and self.point2 == other.point2 and self.color == other.color

    def __repr__(self) -> str:
        """
        Return a string representation of the rectangle.

        :return: A string representation of the rectangle.
        :rtype: str
        """
        return "Rectangle("+str(self.point1)+","+str(self.point2)+",'"+str(self.color)+"')"

    def __str__(self) -> str:
        """
        Return a user-friendly string representation of the rectangle.

        :return: A user-friendly string representation of the rectangle.
        :rtype: str
        """
        return (
            f"I am a {self.color} rectangle with bottom left corner at "
            f"{self.get_bottom_left().get()} and top right corner at "
            f"{self.get_top_right().get()}."
        )


class Canvas:
    "class that represents a canvas that can hold rectangles"

    def __init__(self):
        """
        Initialize an empty canvas.
        """
        self.rectangles = []

    def add_one_rectangle(self, rectangle: Rectangle):
        """
        Add a rectangle to the canvas.

        :param rectangle: The rectangle to add.
        :type rectangle: Rectangle
        """
        self.rectangles.append(rectangle)

    def count_same_color(self, color: str) -> int:
        """
        Count the number of rectangles of a specific color on the canvas.

        :param color: The color to count.
        :type color: str
        :return: The number of rectangles of the specified color.
        :rtype: int
        """
        count = 0
        for rectangle in self.rectangles:
            if rectangle.get_color() == color:
                count += 1
        return count

    def total_perimeter(self) -> float:
        """
        Calculate the total perimeter of all rectangles on the canvas.

        :return: The total perimeter of all rectangles.
        :rtype: float
        """
        total = 0
        for rectangle in self.rectangles:
            total += rectangle.get_perimeter()
        return total

    def min_enclosing_rectangle(self) -> Rectangle | None:
        """
        Find the minimum enclosing rectangle that contains all rectangles on the canvas.

        :return: The minimum enclosing rectangle or None if there are no rectangles on the canvas.
        :rtype: Rectangle | None
        """
        if not self.rectangles:
            return None  # Return None if there are no rectangles on the canvas

        min_x = min(rectangle.get_bottom_left().x for rectangle in self.rectangles)
        min_y = min(rectangle.get_bottom_left().y for rectangle in self.rectangles)
        max_x = max(rectangle.get_top_right().x for rectangle in self.rectangles)
        max_y = max(rectangle.get_top_right().y for rectangle in self.rectangles)

        bottom_left = Point(min_x, min_y)
        top_right = Point(max_x, max_y)

        return Rectangle(bottom_left, top_right, "red")

    def common_point(self) -> bool:
        """
        Find a common point that is contained in all rectangles on the canvas.

        :return: True if a common point exists, otherwise False.
        :rtype: bool
        """
        if not self.rectangles:
            return False  # Return False if there are no rectangles on the canvas

        # Start with the bottom-left and top-right of the first rectangle
        common_bottom_left = self.rectangles[0].get_bottom_left()
        common_top_right = self.rectangles[0].get_top_right()

        for rectangle in self.rectangles[1:]:
            # Update the common bottom-left and top-right points
            common_bottom_left.x = max(common_bottom_left.x, rectangle.get_bottom_left().x)
            common_bottom_left.y = max(common_bottom_left.y, rectangle.get_bottom_left().y)
            common_top_right.x = min(common_top_right.x, rectangle.get_top_right().x)
            common_top_right.y = min(common_top_right.y, rectangle.get_top_right().y)

            # If the rectangles do not overlap, return False
            if (common_bottom_left.x > common_top_right.x or
                    common_bottom_left.y > common_top_right.y):
                return False

        return True

    def __len__(self) -> int:
        """
        Get the number of rectangles on the canvas.

        :return: The number of rectangles on the canvas.
        :rtype: int
        """
        return len(self.rectangles)

    def __repr__(self) -> str:
        """
        Return a string representation of the canvas.

        :return: A string representation of the canvas.
        :rtype: str
        """
        return f"Canvas({self.rectangles})"

    def __str__(self) -> str:
        """
        Return a string representation of the canvas.

        :return: A string representation of the canvas.
        :rtype: str
        """
        return f"Canvas({self.rectangles})"