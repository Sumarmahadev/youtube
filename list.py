list=[10,20,303,404,34,4,3]
print(list[5])
print(list[1:4-1])


list=[]
upadt=[]
i=10
for a in range(0,i+1):
    list.append('*'+str(a))
    print(list)

b=[6756,87,8876,9,90,90]
print(b)
n=len(b)+1
for i in range(0,n):
    if i == 90:
        b[i]=10
        print(b)

print(b)

print("---------------print0------------------------")
lis=[8908.90,90,89,99]
lis[3]=78
lis.append(100)
lis.extend([1.2,3,4,5])
lis.insert(0,22)
for i in lis:
    if lis.count(i)+1:
        print("this one is repated number",i)
    else:
        print(i)   
    
print("repaetting")
def repeat(a):
    for i in a:
        if a.count(i)>1:
            return i 
    return -1
a=[22,3,66,77,87,8,899,99,99,8]
print(repeat(a))

print("count of each vales ")
def count(list):
    freq={}
    
    for i in list:
        if i in freq:
            freq[i]+=1
        else:
            freq[i]=1
        for values, count in freq.items():
            print(f"values those i want to upadte {values} and count of each  value {count}")
 
        







list=[67,78,98,98,0,9878]
print(count(list))


n=5
for i in range(0,n+1):
    for j in range(i+1):
        print('*',end=" ")

    print()




print("next pattren ")
m=5
for i in range(n+1,0,-1):
    for j in range(1,n-i+1):
        print("  ",end=' ')
    for k in range(1,i+1):
        print('k',end=' ')
    print()

