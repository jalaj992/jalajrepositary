
for i in range (1 , 6 ):
    k = 20
    l = 10+i
    for j in range(1 , 7 -i) :
        print (k , end = " ")
        k = k -1
    for m in range (1 , i+1) :
        print (l , end = " ")
        l = l -1
    print()