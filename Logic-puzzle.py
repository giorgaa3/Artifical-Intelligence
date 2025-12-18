import itertools

# People and months
PEOPLE = ["Alex", "Sam", "Leah"]
MONTHS = ["June", "July", "August"]

def all_models():
    """
    Generate all possible assignments:
    mapping: person -> month
    and enforce base constraints:
      - each person exactly one month
      - all people different months
    """
    for perm in itertools.permutations(MONTHS, len(PEOPLE)):
        model = dict(zip(PEOPLE, perm))  # e.g. {"Alex":"June","Sam":"July","Leah":"August"}
        yield model

def satisfies(model, constraints):
    """constraints: list of functions(model)->bool"""
    return all(c(model) for c in constraints)

# Constraints in the given order
def c1(model):  # 1. Sam is born in July or in June
    return model["Sam"] in ["July", "June"]

def c2(model):  # 2. Alex is not born in July
    return model["Alex"] != "July"

def c3(model):  # 3. Leah is born in august
    return model["Leah"] == "August"

def c4(model):  # 4. Sam is not born in august
    return model["Sam"] != "August"

CONSTRAINTS_ORDERED = [c1, c2, c3, c4]

def solve_with_prefix(k):
    """Try solving with first k constraints."""
    constraints = CONSTRAINTS_ORDERED[:k]
    sols = [m for m in all_models() if satisfies(m, constraints)]
    return sols

def pretty(model):
    return ", ".join(f"{p}={model[p]}" for p in PEOPLE)

def main():
    for k in range(1, 5):
        sols = solve_with_prefix(k)
        print(f"\nUsing first {k} constraint(s):")
        print(f"Number of solutions: {len(sols)}")
        for s in sols:
            print("  ", pretty(s))

        if len(sols) == 1:
            print("\n✅ Puzzle becomes uniquely solvable here.")
            print("Final assignment:")
            print("  ", pretty(sols[0]))
            print(f"\nMinimum constraints needed: {k}")
            break
    else:
        print("\n⚠️ Not uniquely solvable even after all constraints.")
        if len(solve_with_prefix(4)) == 0:
            print("No solution exists (contradiction).")

if __name__ == "__main__":
    main()
