x = ["apple", "banana"]
y = ["apple", "banana"]
z = x

print(x is z) # return true because z is the same objct as x (same object = same location in memeory )
print(x is y) #same content but not object 
print(x == y)

print(x is not z)
print(x is not y)
print(x != y)