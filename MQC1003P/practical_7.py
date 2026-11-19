# Experiment 7: N-Queens Problem using Backtracking
def is_safe(board, row, col):
    """Check whether a queen can be placed at (row, col)."""
    for i in range(row):
        if board[i] == col or abs(board[i] - col) == abs(i - row):
            return False
    return True
 
def solve(board, row, n, solutions):
    if row == n:
        solutions.append(board[:])
        return
    for col in range(n):
        if is_safe(board, row, col):
            board[row] = col               # place queen
            solve(board, row + 1, n, solutions)
            board[row] = -1                # backtrack
 
def n_queens(n):
    solutions = []
    solve([-1] * n, 0, n, solutions)
    return solutions
 
def print_board(sol):
    n = len(sol)
    for r in range(n):
        print("  " + " ".join("Q" if sol[r] == c else "." for c in range(n)))
 
n = 4
sols = n_queens(n)
print(f"All solutions for {n}-Queens:")
for k, s in enumerate(sols, 1):
    print(f"Solution {k}: positions (row, col) =",
          [(r + 1, c + 1) for r, c in enumerate(s)])
    print_board(s)
 
n = 8
sols = n_queens(n)
print(f"\nFirst solution for {n}-Queens:")
print_board(sols[0])
print(f"Total number of solutions for {n}-Queens = {len(sols)}")
