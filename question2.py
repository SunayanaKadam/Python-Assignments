# what is the difference between:
# a = 10
# b = 10
# and
# a = [10]
# b = [10]
# explain using id()

a = 10
b = 10
print(id(a))
print(id(b))


a = [10]
b = [10]
print(id(a))
print(id(b))


# id() Function
# The id( ) function returns the unique identity (memory address) of an object. This helps understand how Python manages memory 
# and object references.
# It proves that:
# variables store references, not values
# immutable objects may share memory


# Syntax
# id(object)
# Example
a = 10
b = 10
print(id(a))          # Same memory address
print(id(b))          # Same memory address
# Python reuses immutable objects
# Both variables point to the same object
x = [1, 2, 3]
y = [1, 2, 3]
print(id(x))	         # Different memory address
print(id(y))             # Different memory address
