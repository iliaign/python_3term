import numpy as np
import matplotlib.pyplot as plt
from scipy.linalg import solve

def solve_and_plot(filename):
    with open(filename, 'r') as f:
        lines = f.readlines()
    N = int(lines[0].strip())
    A = []
    for i in range(1, N + 1):
        row = list(map(float, lines[i].strip().split()))
        A.append(row)
    A = np.array(A)
    b = np.array(list(map(float, lines[N + 1].strip().split())))
    x = solve(A, b)
    plt.figure(figsize=(12, 6))
    plt.bar(range(N), x, color='tab:blue')
    
    plt.title(f'Решение системы Ax = b (размерность {N})')
    plt.xlabel('Индекс i')
    plt.ylabel('Значение x[i]')
    plt.grid(True, alpha=0.3)
    

    if N > 20:
        plt.xticks(np.arange(0, N, step=max(1, N//20))) 
        
    plt.tight_layout()
    plt.show()

solve_and_plot('data.txt')