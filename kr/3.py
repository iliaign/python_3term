m, n = map(int, input().split())
matrix = [input().strip() for _ in range(n)]
x, y, r = map(int, input().split())

x_start = max(0, x - r)
x_end = min(m, x + r + 1)

y_start = max(0, y - r)
y_end = min(n, y + r + 1)
for i in range(y_start, y_end):
    print(matrix[i][x_start:x_end])