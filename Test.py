N = eval(input())
for i in range(N):
    S = input()
    RS = S.replace('-','')
    total = 0
    for j in range(len(RS)):
        if j % 2 == 0:
            total += (int(RS[j])*1)
        else:
            total += (int(RS[j])*3)
    N = 10-(total%10)
    if N == 10:
        print(f'{S}-0')
    else:
        print(f'{S}-{N}')