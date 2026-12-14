from collections import deque

# Take input from user
print("Enter the initial puzzle (use 0 for blank):")

start = []

for i in range(3):
    row = list(map(int, input().split()))
    start.extend(row)

start = tuple(start)

# Goal state
goal = (1, 2, 3,
        4, 5, 6,
        7, 8, 0)


# Display puzzle
def display(state):
    for i in range(0, 9, 3):
        print(state[i:i+3])
    print()


# BFS algorithm
def solve(start):
    queue = deque([(start, [])])
    visited = {start}

    moves = [-3, 3, -1, 1]

    while queue:
        state, path = queue.popleft()

        if state == goal:
            return path + [state]

        zero = state.index(0)

        for move in moves:
            new = zero + move

            if new < 0 or new >= 9:
                continue

            if move == -1 and zero % 3 == 0:
                continue

            if move == 1 and zero % 3 == 2:
                continue

            temp = list(state)
            temp[zero], temp[new] = temp[new], temp[zero]

            new_state = tuple(temp)

            if new_state not in visited:
                visited.add(new_state)
                queue.append((new_state, path + [state]))

    return None


# Check input
if len(set(start)) != 9 or set(start) != set(range(9)):
    print("Invalid input! Enter numbers from 0 to 8 exactly once.")

else:
    solution = solve(start)

    if solution:
        print("\nSolution found!")
        print("Total moves:", len(solution) - 1)

        for step in solution:
            display(step)

    else:
        print("No solution exists!")
