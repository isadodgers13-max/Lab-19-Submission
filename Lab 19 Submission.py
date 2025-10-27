# Function 1: Adds two complex numbers
def complexNumberAdder(a, b):
    return a + b

# Function 2: Adds only the real parts of two complex numbers
def complexPartialAdder(a, b):
    return complex(a.real + b.real, 0)

# Main scientific calculator
def scientificCalculator(mathFunction, a, b, *args):
    # Calls the passed-in math function with variable arguments
    return mathFunction(a, b, *args)

# Test cases
if __name__ == "__main__":
    # Create complex numbers
    x = complex(2, 3)   # 2 + 3j
    y = complex(4, 5)   # 4 + 5j

    # 1. Add two complex numbers
    result1 = scientificCalculator(complexNumberAdder, x, y)
    print("Sum of complex numbers:", result1)

    # 2. Add only real parts
    result2 = scientificCalculator(complexPartialAdder, x, y)
    print("Sum of real parts only:", result2)
