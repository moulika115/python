#xoxoxo pattern
n=8
for i in range(1,n+1):
    for j in range(0,n):
        if i%2==0:
            if j%2==0:
                print('o',end='')
            else:
                print('x',end='')
        else:
            if j%2==0:
                print('x',end='')
            else:
                print('o',end='')
    print()