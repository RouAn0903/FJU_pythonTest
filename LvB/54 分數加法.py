import math

def Plus(X, Y):
    XLS = X.split('/')
    a = int(XLS[0])
    b = int(XLS[1])
    YLS = Y.split('/')
    c = int(YLS[0])
    d = int(YLS[1])
    e = (a*d + c*b)
    f = (b*d)
    e, f = Simp(e, f)   
    return f"{e}/{f}"

def Simp(iA, iB):
    g = math.gcd(iA, iB)
    return iA//g, iB//g
    
N = eval(input())
for i in range(N):
    LS = input().split(' ')
    A = LS[0]
    for j in range(1, len(LS)):
        A = Plus(A, LS[j])
    print(A)