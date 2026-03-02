import numpy as np

# 801 = 1 + b + b^2 + ... + b^7
# Multiply by (b - 1): b^8 - 801b + 800 = 0

coeff = [1, 0, 0, 0, 0, 0, 0, -801, 800]

roots = np.roots(coeff)

real_roots = [r.real for r in roots if abs(r.imag) < 1e-8 and r.real > 1]

print("roots:", roots)
print("average branching factor b*:", real_roots[0])