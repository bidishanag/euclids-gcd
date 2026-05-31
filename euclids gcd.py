#euclid's gcd
a=int(input())
b=int(input())
l=[]
l1=[]
if(b%a==0):
    print([1,b,-(b//a)+1,a])
while(b%a!=0):
    r=b%a
    l+=[[1,b,(-b//a)+1,a]]
    b=a
    a=r
#print(l)
if(len(l)>=2):
    w=len(l)-1
    lr=[l[w][0],l[w][1],l[w][2],l[w][3]]
    #print(lr)
    #print("\n")
    for i in range(w-1,-1,-1):
        #l2=[l[i][1],l[i][0],(l1[1]*l[i][1])+1,l[i+1][2]]
        l1=[lr[2]*l[i][0],l[i][1],lr[0]+(lr[2]*l[i][2]),l[i][3]]
        lr=[l1[0],l1[1],l1[2],l1[3]]
    print(l1)
if(len(l)==1):
    print(l[0])

