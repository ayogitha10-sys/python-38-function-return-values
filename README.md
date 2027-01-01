# 38 · Functions with return values

Write a function that returns twice an integer. Store the result and use it in another calculation.

## Worked example

This practice example uses doubling to explain the return statement.

1. Calling `double(6)` assigns 6 to the parameter `number`.
2. Python computes 6 × 2 and returns 12. The function ends here.
3. The caller stores 12 in `result`. The first print displays 12.
4. The next line adds 1 to the saved value and displays 13. The variable still holds 12.

## Compare printing and returning

```python
# This function only displays a number.
def show_double(number):
    print(number * 2)

# The call prints 12 but has no explicit return.
saved = show_double(6)
# Check what was stored.
print(saved)
```

The second line of output is `None`. Use `return` when you want to do more calculations with the result.

## Run the solution

Open [solution.py](solution.py) for the line-by-line comments. Paste it into one Jupyter cell and press **Shift + Enter**, or run these commands from this folder with Python 3.

```bash
python solution.py
python test_solution.py
```

The first command displays the following output.

```text
12
13
```

The second command runs the [tests](test_solution.py). No extra packages are needed.

## Your turn

What does double(double(3)) return?

<details>
<summary>Check your answer</summary>

The inner call returns 6. The outer call doubles 6 and returns 12.

</details>
