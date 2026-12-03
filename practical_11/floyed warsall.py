V = 4

d = [
    [0, 5, 999, 10],
    [999, 0, 3, 999],
    [999, 999, 0, 1],
    [999, 999, 999, 0]
]

for k in range(V):
    for i in range(V):
        for j in range(V):
            d[i][j] = min(d[i][j],
                          d[i][k] + d[k][j])

print("Shortest Distance Matrix:")

for i in range(V):
    print(d[i])
