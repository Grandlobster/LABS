def is_safe(board,row,col,n):
  for i in range(row):
    if (board[i]==col) or abs(board[i]-col) == abs(i-row):
      return False 
  return True

def solve(board,n,solutions,row):
  if row==n:
    solutions.append(board[:])
    return 
  for col in range(n):
    if is_safe(board,row,col,n):
      board[row]=col
      solve(board,n,solutions,row+1)
      board[row]=-1

def n_queens(n):
  solutions=[]
  solve([-1]*n,n,solutions,0)
  return solutions

def print_board(sol):
  n=len(sol)
  for i in range(n):
    for c in range(n):
      if sol[i]==c:
        print("Q",end=" ")
      else:
        print(".",end=" ")
    print()

n=4
sols=n_queens(4)
for s in sols:
  print_board(s)
  print()
        
  
