class Distance:
    def __init__(self, foot=0, inch=0):
        self.foot = foot
        self.inch = inch

    def __str__(self):
        return f'{self.foot}\' {self.inch}"'

    def adjust(self):
        self.foot = self.foot + self.inch//12
        self.inch = self.inch %12
        if(self.inch < 0):
            self.inch = 12 - self.inch
            self.foot = self.foot -1
        if(self.foot < 0):
            raise ValueError
        return self

    def __add__(self, other):
        f = self.foot + other.foot
        i = self.inch + other.inch
        result = Distance(f, i)
        result = result.adjust()
        return result

    

    def __sub__(self, other):
        f = self.foot - other.foot
        i = self.inch - other.inch
        result = Distance(f, i)
        result = result.adjust()
        return result
c1 = Distance(5, 7)
c2 = Distance(1, 9)
c3 = c1 + c2
c4 = c1 - c2
print(c3)
print(c4)