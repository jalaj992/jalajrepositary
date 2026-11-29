a = int(input("enetr a no :"))
k = 2
while(a>=0):
    rem = a%k
    q = a//k
    
    if(rem==0):
        print(k ,"*",q)
        break
        
    k= k +1
    