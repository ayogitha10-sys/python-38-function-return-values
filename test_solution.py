from solution import double

assert double(6) == 12
assert double(0) == 0
assert double(-4) == -8
assert double(6) + 1 == 13
assert double(double(3)) == 12
print("All checks passed.")
