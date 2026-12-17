''' FUNCTIONS
(1) DEFINE vs CALL
(2) Parametr vs Argument
(3) Keyword & default arguments
(4) Scope
'''

print("=== DEFINE (paramete) vs CALL (argument) ===")
# build in function > print(), type()
# function - reusable block of code!
# Instead of block {} in JAVA, Python use indentation!


# DEFINE - build
def greet(a):
    print(f"How do you do, {a}")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# CALL - execute
result1 = greet('Leo')
print("result1:", result1)

result2 = greeting("Justin")
print("result2:", result2)
