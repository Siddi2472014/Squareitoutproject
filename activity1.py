def square_values(start, end):
    squares = []
    for num in range(start, end + 1):
        squares.append(num ** 2)
    return squares
def filter_odd_even(squares):
    odd_squares = []
    even_squares = []
    for square in squares:
        if square % 2 == 0:
            even_squares.append(square)
        else:
            odd_squares.append(square)
    return odd_squares, even_squares
start_range = int(input("Enter the starting range: "))
end_range = int(input("Enter the ending range: "))
squared_values = square_values(start_range, end_range)
print(squared_values)
print("Squares of odd numbers:", filter_odd_even(squared_values)[0])
print("Squares of even numbers:", filter_odd_even(squared_values)[1])
