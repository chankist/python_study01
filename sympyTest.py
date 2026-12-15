from fractions import Fraction

import sympy

x = sympy.symbols("x")

f = sympy.Eq(x*Fraction("2/5"), 1760)
#방정식
result = sympy.solve(f)#결과 값이 리스트로 반환
print(result)

f2 = sympy.Eq(x**2, 1)
result2 = sympy.solve(f2)
print(result2)

x, y = sympy.symbols('x y')
f01 = sympy.Eq(x+y, 10)
f02 = sympy.Eq(x-y, 4)
result3 = sympy.solve([f01, f02])

print(result3)