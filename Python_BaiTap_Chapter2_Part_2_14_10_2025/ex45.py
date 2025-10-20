def get_first_five_squares():
    squares = []
    for i in range(1, 21):
        squares.append(i ** 2)
    return squares[:5]

print("First five squares:", get_first_five_squares())
