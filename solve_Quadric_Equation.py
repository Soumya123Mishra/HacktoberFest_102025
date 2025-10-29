import math

def findRoots(a, b, c):
    # If a is zero, it's not 
    # a quadratic equation
    if a == 0:
        print("imaginary")
        return

    # Calculate discriminant D = b^2 - 4ac
    D = b * b - 4 * a * c

    # If discriminant is negative,
    # roots are imaginary
    if D < 0:
        print("imaginary")
        return

    # Compute square root of discriminant
    sqrtD = math.sqrt(D)

    # Compute both roots using 
    # quadratic formula
    r1 = math.floor((-b + sqrtD) / (2.0 * a))
    r2 = math.floor((-b - sqrtD) / (2.0 * a))

    # Ensure roots are printed 
    # in decreasing order
    if r1 < r2:
        r1, r2 = r2, r1

    # Print both roots
    print(r1, r2)

if __name__ == "__main__":
    a = 1
    b = -7
    c = 12
    findRoots(a, b, c)
