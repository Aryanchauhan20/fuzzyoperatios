n = int(input("Enter number of elements: "))

U = []
A = []
B = []

# Input universe
for i in range(n):
    U.append(input("Enter set value: "))

# Input membership values of A
for i in range(n):
    A.append(float(input("Enter membership value of A: ")))

# Input membership values of B
for i in range(n):
    B.append(float(input("Enter membership value of B: ")))

# Display sets
print("\nUNIVERSE:", U)
print("SET A:", A)
print("SET B:", B)

# Union
print("\nUNION:")
for i in range(n):
    print(U[i], ":", max(A[i], B[i]))

# Intersection
print("\nINTERSECTION:")
for i in range(n):
    print(U[i], ":", min(A[i], B[i]))

# Complement A
print("\nCOMPLEMENT A:")
for i in range(n):
    print(U[i], ":", round(1 - A[i], 2))

# Complement B
print("\nCOMPLEMENT B:")
for i in range(n):
    print(U[i], ":", round(1 - B[i], 2))

# Difference A - B
print("\nDIFFERENCE A-B:")
for i in range(n):
    print(U[i], ":", round(min(A[i], 1 - B[i]), 2))

# Irrigation strategy
print("\nIRRIGATION STRATEGY:")
for i in range(n):
    dryness = min(A[i], 1 - B[i])

    if dryness >= 0.7:
        print(U[i], ": Immediate watering")
    elif dryness >= 0.3:
        print(U[i], ": Medium water needs")
    else:
        print(U[i], ": No watering needed")
