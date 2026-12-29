a=[1,1,0,1,1,1,0,1,1,1,1]
for i in a:
    if i == 1:
        a.remove(i)
        a.append(i) 
    print(a)    