def get_squares_except_first_five():
    squares = [i ** 2 for i in range(1, 21)]
    return squares[5:]

print("Squares (excluding first five):", get_squares_except_first_five())
