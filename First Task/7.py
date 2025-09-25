def fib_seq(n):
    a, b = 0, 1
    for i in range(n):
        print(a, end=" ")
        a, b = b, a+b

n = int(input("Enter n: "))
fib_seq(n)
