import copy
a = [[1,2], [3,4]]
b = copy.copy(a)        # shallow copy → shares inner lists
c = copy.deepcopy(a)    # deep copy → completely independent

print(a)
print(b)
print(c)

a[0][0] = 8

print(a)
print(b)
print(c)