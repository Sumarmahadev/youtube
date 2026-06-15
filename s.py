'''
num =int(input("enter a num"))
if num<=1:
    print("Not prime number")
else:

    for i in range(2,num):
        if num%i==0:
            print("Not a number")
            break
        else:
            print("Number is prime  number")

'''

s=1
end=20

for num in range(s,end+1):
    if num>1:
        for i in range(2,int(num*0.5)+1):
            if num % i == 0:
                print(f"Not prime {num}")
            break
        else:
            print(f" yes this number is  a prime number {num} ")


str1='Apple'
str2="Grape"
com_lt=set(str1) & set(str2)
print(com_lt)



import string

text="sumar @ 7&^9T9Y)0sbodd"
clean="".join(  ch for ch in text if ch not in string.punctuation)
print(clean)

# delete the Conaonts
import re
text="ueye9e8-"
b=re.sub(r'(?i)[^aeiou\s\d\_]',' ',text)
print(b)


# to check the occureabce of each string
s="sumarr"
fre={}
for ch in s:
    if ch in fre:
        fre[ch]+=1
    else:
        fre[ch]=1
for ch,occures  in fre.items():
    print(f"{ch} occures {occures} times")


#a words doesnot repeat 
from collections import Counter
def sen(san):
    words=san.lower().split()
    f=Counter(words)

    for wor in words:
        if f[wor]==1:
            return wor
    return -1 

print(sen("this this mg T namew "))

#check weather two string anoganms of each other 
def ar(s1,s2):
    return sorted(s1) == sorted(s2)
print(ar("race","care"))
print(ar("cat","dog"))



def rev(arr):
    s=list(arr)
    l=0
    r=len(s)-1
    while l<r:
        s[r],s[l]=s[l],s[r]
        l+=1
        r-=1
    return ''.join(s)
print(rev("sumar"))




#palindrome
def pali(s):
    l=0
    r=len(s)-1
    while l<r:
        if s[l]!=s[r]:
            return False
        l+=1
        r-=1   
    return True 

print(pali("mom"))




#squrae 
n=4
for i in range(n):
    for j in range(n):
        print("*",end='')
    print()

#right triangle
n=4
for i in range(1,n+1):
    for j in range(i):
        print("*",end=" ")
    print()


print()

#unverted trinagle



n=4
for i in range(n,0,-1):
    for j in range(i):
        print("*",end=" ")
    print()



n=4
for i in range(1,n+1):
    for j in range(n):
        if j<n-i:
            print(" ", end=" ")
        else:
            print("*", end=" ")
    print()

n = 4
num = 1
for i in range(1, n+1):
    for j in range(i):
        print(num, end=" ")
        num += 1
    print()


n = 4
for i in range(1, n+1):
    for j in range(i):
        print(i, end=" ")
    print()


n = 4
for i in range(1, n+1):
    for j in range(1, i+1):
        print(j, end=" ")
    print()




list1=[1,2,3,4,4,54,5,5,5]
uni=[]
dub=[]
for ele in list1:
    if list1.count(ele)==1:
        if ele not in uni:
            uni.append(ele)
    elif ele not in dub:
        dub.append(ele)
print(uni)
print(dub)


def non_repeat(s):
    fre={}

    for i in s:
        fre[i]=fre.get(i,0)+1

    for ch in s:
        if fre[ch]==1:
            return ch
    return None


a=non_repeat('abababaababh')
print(a)
def non(d):
    for ch in d:
        if d.count(ch)==1:
            return ch
    return None
print(non('abababac'))



from collections import Counter
text="ran aream ram ram "
texts=text.split()
words_count=Counter(texts)
dub=[word for word,freq in words_count.items() if  freq>1]
print(dub)




text="ran aream ram ram "
texts=text.split()
dub=set()
for words in texts:
    if texts.count(words)>1:
        dub.add(words)

for word in dub:
    print(word)


def largest(s):
    largests=sec=float('-inf')

    for num in s:
        if num > largests:
            sec=largests
            largests=num
        elif num!=largests and num>sec:
            sec=num
    return sec

print(largest([45,546,76,78,8]))



def miss(nums):
    n=len(nums)+1
    out=n*(n+1)//2
    sums=sum(nums)
    return out-sums

print(miss([1,2,3,4,6,]))


def is_prime(num):
    if num<=1:
        print("not a prime  number")
    for i in range(2,num):
        if num%i==0:
            print("Not a prime number")
            break
        else:
            print("its a prime number")

print(is_prime(9))



def move(nums):
    pos=0
    for i in range(len(nums)):
        if nums[i]!=0:
            nums[pos]=nums[i]
            pos+=1

    while pos<len(nums):
        nums[pos]=0
        pos+=1

    return nums
print(move([0,1,0,3,12]))


def revere(s):
    leg=0
    right=len(s)-1

    while leg<right :
        s[leg],s[right]=s[right],s[leg]
        leg+=1
        right-+1
    return s
print(revere([78,9,9,9,87,9]))


def strinss(s):
    li=list(s)
    l=0
    right=len(s)-1

    while l<right:
        li[l],li[right]=li[right],li[l]
        l+=1
        right-=1
    return ''.join(li)
print(strinss("sumart"))

def fact(a):
    if a==0:
        return 0
    elif a==1:
        return 1
    return fact(a-1)+ fact(a-1)
print(fact(8))





# strong number






a = int(input())



'''



data={
    "name":"Sumar",
    "skills":["python","Django"]
}
print(data["name"])
print(data["skills"][0])



# convert json to python 
import json 
json_data='{"name":"sumar","age":22}'
data=json.loads(json_data)
print(data)
print(data['name'])


#convert python object to json 
import json
data={"name":"sumr",
"age":22}
json_data=json.dumps(data)
print(json)
'''
import json

# Example: Converting a dictionary to a JSON string
data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)
print(json_string)
print()
