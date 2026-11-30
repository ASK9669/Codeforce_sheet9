# n = int(input())
# x = 1378 
# y = x**n
# print(y%10)

n = int(input())

if n == 0:
    print(1)
else:
    r = n % 4

    if r == 0:
        print(6)
    elif r == 1:
        print(8)
    elif r == 2:
        print(4)
    else:
        print(2)