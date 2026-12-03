N = int(input())
A = int(input())
total = 0
for i in range(N):
    total += A%10
    A = A//10
print(total)