from scipy.optimize import linprog # type: ignore

# maximize 40x + 30y  -> minimize -40x -30y
c = [-40, -30]

# Constraints:
# x + y <= 48
# 2x - y <= 0  (equivalent to y >= 2x)
A_ub = [
    [1, 1],
    [2, -1]
]
b_ub = [48, 0]

# bounds: x>=0, y>=0
bounds = [(0, None), (0, None)]

res = linprog(c=c, A_ub=A_ub, b_ub=b_ub, bounds=bounds, method="highs")

if res.success:
    x, y = res.x
    max_profit = 40*x + 30*y
    print(f"x (Product X) = {x}")
    print(f"y (Product Y) = {y}")
    print(f"Max profit = {max_profit}")
else:
    print("No feasible solution:", res.message)
