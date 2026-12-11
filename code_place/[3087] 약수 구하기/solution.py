def divisors(n):
    return [i for i in range(1, n + 1) if n % i == 0]

N = int(input())
print(*divisors(N))