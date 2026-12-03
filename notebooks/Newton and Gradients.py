def f(x):
    return x**3-4*x

def df(x):
    return 3*x**2-4

def ddf(x):
    return 6*x

def g(x):
    return x**4-17*x**2-34*x+2

def dg(x):
    return 4*x**3-34*x-34

def ddg(x):
    return 12*x**2-34


x=5
i = 0

# Example of Newton's Method used to find a local min.

while i<10 and abs(df(x))>0.000001:
    print(x,df(x))
    x = float(x-df(x)/ddf(x))
    i += 1
print(x,f(x),df(x))

# Using Gradient Desent

x=5
for i in range(5):
    print(x,f(x))
    x = x-df(x)*0.05

    
print("\nNow do it with DATA!!!!\n")
P = [1,3]
Q = [3,1]
R = [4,2]
Data = [P,Q,R]
a = 1
b = 1
def L(data,a,b):
    sum = 0
    for pt in data:
        sum += (pt[1]-(a*pt[0]+b))**2
    return sum

def La(data,a,b):
    sum = 0
    for pt in data:
        sum += 2*(pt[1]-(a*pt[0]+b))*-pt[0]
    return sum

def Lb(data,a,b):
    sum = 0
    for pt in data:
        sum += 2*(pt[1]-(a*pt[0]+b))*-1
    return sum

ds = 0.001
for i in range(10):
    print(a,b,L(Data,a,b))
    a = a-La(Data,a,b)*ds
    b = b-L(Data,a,b)*ds