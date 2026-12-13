a = 10
b = 10
print(id(a) == id(b))


#  variables store references, not values
# immutable objects may share memory


# Syntax
# id(object)
# Example
a = 10
b = 10
print(id(a))          # Same memory address
print(id(b))          # Same memory address
