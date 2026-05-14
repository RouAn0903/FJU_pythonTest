def isPrime(X):
    if X == 2:
        return True
    else:
        for i in range(2, int(X**0.5)+1):
            if X % i == 0:
                return False
        return True
            
N = eval(input())
for i in range(N):
    n = int(input())

    count = 0
    num = 1
    while count < n:
        num +=1
        if isPrime(num):
            count +=1

    print(num)