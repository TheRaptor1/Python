a=0
b=1
d=0
series=[]
f=int(input('number: '))
while d < f:
    c=a+b
    a=b
    b=c
    d=c
    series.append(c)
    print(c)
if f in series:
    print('it is fibonnaci')
else:
    print('it is not fibonnaci')
