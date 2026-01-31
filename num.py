def num(n):
    if n == 0:
        return
    print(n-1)
    num(n-1)

num(5)
