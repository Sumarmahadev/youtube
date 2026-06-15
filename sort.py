#logest consgetive sequences 
def  boss(numm):
    my_set=set(numm)
    logest=0
    for num in my_set:
        if num-1 not in my_set:
            x=num
            count=1
            while x+1 in my_set:
                count+=1
                x+=1
            logest=max(logest,count)
    return logest 


print(boss([1,2,3,4,4,554,4,5,6,6,6]))





#binary search 
def binary_serach(arr,target):
    left=0
    right=len(arr)-1

    while left<=right:
        mid=(left+right)//2

        if arr[mid]==target:
            return mid
        elif arr[mid]<target:
            left=mid+1

        else:
            right=mid-1
    return -1


arr = [2, 5, 8, 12, 16, 23, 27, 31]
print(binary_serach(arr, 27))   # Output: 6
print(binary_serach(arr, 10)) 




def binarySearch(arr, target):
    left = 0
    right = len(arr) - 1

    while left <= right:           # ← keep searching while valid range
        mid = (left + right) // 2  # ← find middle index

        if arr[mid] == target:
            return mid             # ✅ Found!
        elif arr[mid] < target:
            left = mid + 1         # 🔼 search RIGHT half
        else:
            right = mid - 1        # 🔽 search LEFT half

    return -1  # ❌ not found

# Test
arr = [2, 5, 8, 12, 16, 23, 27, 31]
print(binarySearch(arr, 27))   # Output: 6
print(binarySearch(arr, 10))   # Output: -1



def last(arr,target):
    right=0
    left=len(arr)-1
    result=-1


    while left<=right:
        mid=(left+right)//2

        if arr[mid]==target:
            result=mid
            left=mid+1
            
        elif arr[mid]<target:
            left=mid+1

        else:
            right=mid-1
    return result





def first(arr,target):
    left=0
    right=len(arr)-1
    result=-1

    while left<right:
        mid=(left+right)//2

        if arr[mid]==target:
            result=mid
            right=mid-1
        elif arr[arr]<target:
            left=mid+1
        else:
            right=mid-1
    return result