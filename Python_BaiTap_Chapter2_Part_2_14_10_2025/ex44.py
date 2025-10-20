def get_squares():
    squares = []
    for i in range(1, 21):
        squares.append(i ** 2)
    return squares

print(get_squares())
