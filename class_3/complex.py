class Complex:
    def __init__(self, real=0, image=0):
        self.real = real
        self.image = image

    def __str__(self):
        return f"{self.real} + {self.image} i"

    def __add__(self, other):
        r = self.real + other.real
        i = self.image + other.image
        return Complex(r, i)

c1 = Complex()
c2 = Complex(5, 7)
c3 = c1 + c2
print(c3)