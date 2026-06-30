import sys

a = int(sys.argv[1])
b = int(sys.argv[2])
print("Before swapping")
print(a)
print(b)
temp = a
a = b
b = temp
print("After swapping")
print(a)
print(b)
