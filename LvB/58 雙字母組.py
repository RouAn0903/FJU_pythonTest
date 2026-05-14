N = eval(input())
for i in range(N):
    S = input()
    BLS = []
    for j in range(len(S)-1):
        bs = S[j:j+2]   #用 slicing 取出連續兩個字元
        if bs not in BLS:
            BLS.append(bs)
    print(len(BLS))