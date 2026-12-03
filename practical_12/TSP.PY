def TSP(curr, visited, cost, dp):
    n = len(cost)

    if len(visited) == n:
        return cost[curr][0]

    key = (curr, tuple(visited))

    if key in dp:
        return dp[key]

    ans = float('inf')

    for i in range(n):
        if i not in visited:
            visited.append(i)

            total = cost[curr][i] + TSP(i, visited, cost, dp)

            ans = min(total, ans)

            visited.pop()

    dp[key] = ans
    return ans


n = int(input("Enter number of cities: "))
cost = []

for i in range(n):
    cost.append(list(map(int, input().split())))

visited = [0]
dp = {}

ans = TSP(0, visited, cost, dp)

print("Minimum cost:", ans)
