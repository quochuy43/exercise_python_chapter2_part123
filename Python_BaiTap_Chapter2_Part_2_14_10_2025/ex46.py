def get_last_five_squares():
    squares = [i ** 2 for i in range(1, 21)]
    return squares[-5:]

print("Last five squares:", get_last_five_squares())
