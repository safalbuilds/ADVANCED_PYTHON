import pdb

print("Hello world")

def fact(n):
    fact = 1
    for i in range(1, n+1):
        fact *= i
    return fact

pdb.set_trace()
print(fact(5))
print(fact('a'))
