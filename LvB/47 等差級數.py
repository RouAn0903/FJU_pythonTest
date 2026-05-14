N = eval(input())
for i in range(N):
    S = input().split(' ')
    m = int(S[0])
    MAX = int(S[1])
    total = 1
    j = 1
    num = 0
    while True:
        total = total + (j*m+1) 
        if total > MAX:
            break
        num = j*m+1
        j+=1
    print(num)