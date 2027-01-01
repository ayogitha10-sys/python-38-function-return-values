# Define a function that accepts one number.
def double(number):
    # Multiply by two and send the answer back to the caller.
    return number * 2


# Run the example only when executing the file directly.
if __name__ == "__main__":
    # Save the returned value, 12, in a variable.
    result = double(6)
    # Display the saved answer.
    print(result)
    # Reuse the same answer to calculate 13.
    print(result + 1)
