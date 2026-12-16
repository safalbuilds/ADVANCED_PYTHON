# Distance class => feet, inch, init, add, sub, str, repr

class Distance:
    def __init__(self, foot=0, inch=0):
        self.foot = foot
        self.inch = inch

    def __str__(self):
        return f'{self.foot}\' {self.inch}"'

    def __add__(self, other):
        f = self.foot + other.foot
        i = self.inch + other.inch
        f = f + i//12
        i = i %12
        return Distance(f, i)

    def __sub__(self, other):
        f = self.foot - other.foot
        i = self.inch - other.inch
        if(i < 0):
            i = 12 + i
            f = f -1
        if(f < 0):
            raise ValueError
        return Distance(f, i)

    def __repr__(self):
        return f'({self.foot}, {self.inch})'

"""
    word = "hello\nworld"
    str(word) :
    hello
    world
    repr(word) :
    'hello\nworld'
"""

# test:
try:
    d1 = Distance(5, 7)
    d2 = Distance(1, 9)

    d3 = d1 + d2
    d4 = d2 - d1

    print("Distance 1:", d1)
    print("Distance 2:", d2)
    print("\nAddition:", d3)
    print("Subtraction:", d4)
    print("\nUsing repr():")
    print(repr(d1))
    print(repr(d2))
    print(repr(d3))
    print(repr(d4))

except ValueError:
    print("Negative distance detected")