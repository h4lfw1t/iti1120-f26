import math

class Point:
    'class that represents a point in the plane'

## exectuting Point(2,3)
## 1. creates an object of type point
## 2. calls an objects __init__ method
## 3. produces an object's memory address

## Assigning to a new variable using dot operator
## CREATES THAT VARIABLE INSIDE OF THE OBJECT

## Variables INSIDE of an object are called INSTANCE variables

## __init__ is method that is called to initialize the object (create it and initialize its variables)
## the first parameter of method is usually called self
## self refers to the object that is being initialized


#    constructor
#    notice two underscores
    def __init__(self, xcoord=0, ycoord=0):
        ''' (Point, float, float) -> None
        >>> p=Point(2,3)
        >>> p.x
        >>> 2
        >>> p.y
        >>> 3

        initialize point coordinates to (xcoord, ycoord)'''
        self.x = xcoord
        self.y = ycoord

    def setx(self, xcoord):
        ''' (Point,float)->None
        set x coordinate of point to xcoord'''
        self.x = xcoord

    def sety(self, ycoord):
        ''' (Point,float)->None
        set y coordinate of point to ycoord'''
        self.y = ycoord

    def get(self):
        '''(Point)->tuple
        return a tuple with x and y coordinates of the point'''
        return (self.x, self.y)

    def move(self, dx, dy):
        '''(Point,float,float)->None
        change the x and y coordinates by dx and dy'''
        self.x += dx
        self.y += dy

    def distance(self, other: Point):
        '''(Point,Point)->float
        Euclidean distance between two points'''
        return math.sqrt(math.pow(self.x-other.x, 2) + math.pow(self.y-other.y, 2))

    def up(self):
        '''(Point)->None
        move the point up one unit'''
        self.move(0, 1)

    def down(self):
        '''(Point)->None
        move the point down one unit'''
        self.move(0, -1)

    def left(self):
        '''(Point)->None
        move the point left one unit'''
        self.move(-1, 0)

    def right(self):
        '''(Point)->None
        move the point right one unit'''
        self.move(1, 0)

    def __eq__(self, other):
        'self == other if they have the same coordinates'
        return self.x == other.x and self.y == other.y
    def __repr__(self):
        'return canonical string representation Point(x, y)'
        return 'Point('+str(self.x)+','+str(self.y)+')'


class Animal:
    'represents an animal'

    def __init__(self, species='animal', language='make sounds', age=0):
        self.spec = species
        self.lang = language
        self.age = age

    def setSpecies(self, species):
        'sets the animal species'
        self.spec = species

    def setLanguage(self, language):
        'sets the animal language'
        self.lang = language

    def speak(self):
        'prints a sentence by the animal'
        print('I am a', self.spec,'and I', self.lang)

    def getAge(self):
        'returns the age of the animal'
        return self.age


class Bird(Animal): # class Bird inherits all atributes (data and method) from class Animal 
    'represents a bird'

    def speak(self):
        'prints bird sounds'
        print(self.language * 3)



class Card:
    'represents a playing card'

    def __init__(self, rank, suit):
        'initialize rank and suit of card'
        self.rank = rank
        self.suit = suit

    def getRank(self):
        'return rank'
        return self.rank

    def getSuit(self):
        'return suit'
        return self.suit    

    def __repr__(self):
        'return formal representation'
        return 'Card('+self.rank+','+self.suit+')'

    def __eq__(self, other):
        'self == other if rank and suit are the same'
        return self.rank == other.rank and self.suit == other.suit

    def __gt__(self, other):
        'self > other if rank is greater than other'
        return self.rank > other.rank

    def __ge__(self, other):
        'self >= other if rank is greater than or equal to other'
        return self.rank >= other.rank

    def __lt__(self, other):
        'self < other if rank is less than other'
        return self.rank < other.rank

    def __le__(self, other):
        'self <= other if rank is less than or equal to other'
        return self.rank <= other.rank


class Deck:
    'represents a deck of 52 cards'

    # ranks and suits are Deck class variables
    ranks = {'2','3','4','5','6','7','8','9','10','J','Q','K','A'}

    # suits is a set of 4 Unicode symbols representing the 4 suits 
    suits = {'\u2660', '\u2661', '\u2662', '\u2663'}

    def __init__(self):
        'initialize deck of 52 cards'
        self.deck = []          # deck is initially empty

        for suit in Deck.suits: # suits and ranks are Deck
            for rank in Deck.ranks: # class variables
                # add Card with given rank and suit to deck
                self.deck.append(Card(rank,suit))

    def dealCard(self):
        'deal (pop and return) card from the top of the deck'
        return self.deck.pop()

    def shuffle(self):
        'shuffle the deck'
        random.shuffle(self.deck)


    def __len__(self):
        'returns size of deck'
        return len(self.deck)

    def __repr__(self):
        'returns canonical string representation'
        return 'Deck('+str(self.deck)+')'

    def __eq__(self, other):
        '''returns True if decks have the same cards
           in the same order'''
        return self.deck == other.deck


class BankAccount:
    def __init__(self, balance: float = 0.00):
        self.balance = balance

    def withdraw(self, amount: float):
        '''(BankAccount, float)->None
        withdraw amount from account'''
        if amount > self.balance:
            raise ValueError('Insufficient funds')
        self.balance -= amount

    def deposit(self, amount: float):
        '''(BankAccount, float) -> None
        deposit amount into account'''
        if amount < 0:
            raise ValueError('Invalid amount')
        self.balance += amount

    def balance(self):
        '''(BankAccount) -> float
        returns the balance of the account'''
        return self.balance

    def __repr__(self):
        'returns canonical string representation'
        return 'BankAccount('+str(self.balance)+')'


class PingPong:
    def __init__(self):
        self.count = 0

    def next(self):
        '''(PingPong) -> str
        increments self.count; if self.count is odd, returns "PING", else returns "PONG"'''
        self.count += 1
        if self.count % 2 == 1:
            return 'PING'
        else:
            return 'PONG'


class Queue:
    def __init__(self):
        self.queue = []

    def enqueue(self, item):
        self.queue.append(item)

    def dequeue(self):
        return self.queue.pop(0)

    def isEmpty(self):
        return len(self.queue) == 0

    def __eq__(self, other: object):
        if not isinstance(other, Queue):
            return False
        return self.queue == other.queue

    def __repr__(self):
        return 'Queue('+str(self.queue)+')'

    def __len__(self):
        return len(self.queue)


class Vector(Point):
    def __init__(self, x: int, y: int):
        '''Initializes a vector centered at the origin'''
        super().__init__(x, y)

    def __add__(self, other: Vector):
        return Vector(self.x + other.x, self.y + other.y)

    def __mul__(self, other: Vector):
        return Vector(self.x * other.x, self.y * other.y)

    def __repr__(self):
        return "Vector(" + str(self.x) + ", " + str(self.y) + ")"

    def __str__(self):
        return f"({self.x}, {self.y})"


class Marsupial:
    def __init__(self, color: str):
        self.color = color if color else None
        self.pouch = []

    def put_in_pouch(self, object: str):
        self.pouch.append(object)

    def pouch_contents(self):
        return self.pouch

    def __str__(self):
        return f"I am a {self.color} Marsupial"


# Exercise 7b
class Kangaroo(Marsupial):
    def __init__(self, color: str, x: int, y: int):
        super().__init__(color)
        self.position = Vector(x, y)

    def jump(self, dx: int, dy: int):
        self.position = self.position + Vector(dx, dy)

    def __str__(self):
        return f"I am a blue Kangaroo located at coordinates {self.position}"


# Exercise 8
class Points:
    def __init__(self, points: list[Point] | None = None):
        self.points = points if points else []

    def add(self, x: int, y: int):
        self.points.append(Point(x, y))

    def left_most_point(self):
        '''Returns the left-most point in the list of points. If there are multiple points with the
        same left-most x-coordinate, returns the one with the smallest y-coordinate.'''
        left_most = self.points[0]
        for point in self.points:
            if point.x < left_most.x:
                left_most = point
            elif point.x == left_most.x and point.y <= left_most.y:
                left_most = point
        return left_most

    def __len__(self):
        return len(self.points)

    def __repr__(self):
        return f"Points({self.points})"