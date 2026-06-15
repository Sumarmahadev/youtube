import json
data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)
print(json_string)


def fib(a):
    if a==0:
        return 0
    elif a==1:
        return 1
    else:
        return fib(a-1)+fib(a-2)
    
print(fib(2))


def fib(a):
    if a == 0:
        return 0
    elif a == 1:
        return 1
    else:
        # Change (a-2) to fib(a-2)
        return fib(a-1) + fib(a-2)
print(fib(4))




def conte(a):
    fre={}
    for i in a:
        if i in fre:
            fre[i]+=1
        else:
            fre[i]=1
    return fre
print(conte([5,7,8,8,9]))




def fac(num):
    if num==0 or num==1:
        return 1
    
    return num*fac(num-1)

print(fac(5))
print(fac(7))

def fib(num):
    if num==1:
        return 1
    elif num==0:
        return 0
    
    return fib(num-1)+fib(num-2)
print(fib(6))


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


import json
data={"name":"sumr","age":22}
json_data=json.dumps(data)
print(json_data)

import json
data = {"name": "Alice", "age": 30}
json_string = json.dumps(data)
print(json_string)




# convert json to python 
import json 
json_data='{"name":"sumar","age":22}'
data=json.loads(json_data)
print(data)
print(data['name'])


import json 
json_data='{"name":"amar","age":34}'
data=json.loads(json_data)
print(data)
print(data['name'])





#convert python object to json 
import json
data={"name":"sumar","age":22}
json_data=json.dumps(data)
print(json_data)



#group anagrams 
from collections import defaultdict

def group(strs):
    map=defaultdict(list)
    for s in strs:
        key=tuple(sorted(s))
        map[key].append(s)
    return list(map.values())
print(group(["eat","tea","tan"]))\

from collections import defaultdict
def gr(a):
    map=defaultdict(list)
    for s in a:
        key=tuple(sorted(s))
        map[key].append(s)
    return list(map.values())

print(gr(["Sumar","ramasu","amar"]))


def toes(nums,target):
    seen={}
    for i, num in enumerate(nums):
        diff=target-num
        if diff in  seen:
            return[seen[diff],i]
        seen[num]=i
print(toes([2,7,11,15],9))



def two(a,target):
    seen={}
    for i,num in enumerate(a):
        diff=target-num
        if diff in seen:
            return [seen[diff],i]
        seen[num]=i
print(two([2,7,11,15],9))


def HasCycle(head):
    slow=head
    fast=head
    while fast and fast.next:
        slow=slow.next
        fast=fast.next.next
        if slow==fast:
            return True
    return False


def logest(s):
    seen={}
    left=0
    max_len=0
     
    for right ,char in enumerate(s):
        if char in seen and seen[char]>=left:
            left=seen[char]+1

        seen[char]=right
        max_len=max(max_len,right-left+1)
    return max_len

print(logest("abcdddddaaa"))
    

def sumar(s):
    seen={}
    left=0
    max_len=0



    for right,char in enumerate(s):
        if char in seen and seen[char]>=left:
            left=seen[char]+1
        seen[char]=right
        max_len=max(max_len,right-left+1)
        print(f"{right} ,{char}")

    return max_len

print(sumar('abcdb'))



#
