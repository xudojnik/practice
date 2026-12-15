# Dunder __ builtins__, __init__

message = "PYTHON: Everything is object!"
result = type(message)
print("result:", result)

''' In Python, there are builtin tools:
(1) TYPES > int float str list dict
(2) FUNCTION > print() len() input () type() str() int()
(3) CONSTANTS > True False None
'''

print(dir(__builtins__))


