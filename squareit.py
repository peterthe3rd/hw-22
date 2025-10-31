
start, end = map(int, input("Enter start and end: ").split())
if start > end:
    start, end = end, start
squares = [n * n for n in range(start, end + 1)]
print("Squares:", squares)
print("Even squares:", [s for s in squares if s % 2 == 0])
print("Odd squares:", [s for s in squares if s % 2 != 0])