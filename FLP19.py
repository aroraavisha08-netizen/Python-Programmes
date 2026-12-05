import numpy as np
n = int(input())
numbers = list(map(int, input().split()))
a = np.array(numbers)
print("Maximum:", np.max(a))
print("Minimum:", np.min(a))
print(f"Mean: {np.mean(a):.2f}")
print("Odd Indices:", a[1::2])
new = a + 5
print("After Adding 5:", new)
