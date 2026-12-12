print("Hello world")

# lazy import math

set1 = {2, 3, 12}
set2 = {3*i for i in range(0,10)}
set3 = set1.union(set2)
set4 = set1.intersection(set2)
set5 = set1.difference(set2)

print(set1)
print(set2)
print(set3)
print(set4)
print(set5)

dict1 = {
    'name':'Safal',
    'age': 20, 
    'bbs':'dkwtd'
}