def power(a, n):
    # Base case
    if n == 0:
        return 1
    elif n == 1:
        return a
    
    # Recursive case: divide and conquer
    half = power(a, n // 2)
    
    if n % 2 == 0:
        return half * half
    else:
        return a * half * half


# ---- Main program ----
if __name__ == "__main__":
    a = float(input("Enter the base (a): "))
    n = int(input("Enter the exponent (n): "))

    result = power(a, n)
    print(f"{a}^{n} = {result}")

    # ---- Part 2: Recurrence Relation Analysis ----
    print("\n--- Part 2: Recurrence Relation Analysis ---")
    print("""
  
Recursive case:
    For n > 1, the algorithm computes power(a, n//2) once,
    then multiplies the results as follows:
        - If n is even: one multiplication (half * half)
        - If n is odd: two multiplications (a * half * half)

Therefore, the recurrence can be expressed as:
    M(n) = M(n/2) + 1,   if n is even
    M(n) = M(n//2) + 2,  if n is odd

For simplicity, if n = 2^k :
    M(n) = M(n/2) + 1
         = M(n/4) + 2
         = M(n/8) + 3
         ...
         = M(1) + log2(n)
         = 0 + log2(n)

Thus, the number of multiplications for n = 2^k is:
    M(n) = log₂(n)

""")
