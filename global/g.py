x = 10  # Global variable

def display():
    global x
    y = 20  # Local variable

    print("Global variable:", x)
    print("Local variable:", y)

    x = 50  # Modifying global variable

display()

print("Modified global variable:", x)