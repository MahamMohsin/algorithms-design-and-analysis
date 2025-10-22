import sys
def mergeCount(arr,l,m,r):
    left=arr[l : m+1]
    right=arr[m+1:r+1]
    i=j=0
    k=l
    inv_count=0

    while i<len(left) and j <len(right):
        if left[i]<=right[j]:
            arr[k]=left[i]
            i += 1
        else:
            arr[k] = right[j]
            j+=1

            inv_count = inv_count+(len(left)-i)
        
        k = k+1

    while  i<len(left):
        arr[k]=left[i]
        i = i+1
        k = k+1

    while  j<len(right):
        arr[k]=right[j]
        j = j+1
        k = k+1

    return inv_count


def mergesortCount(arr,l,r):
    #merge sort for counting the inevrsions by recursions
    inv_count = 0
    if l<r:
        m=(l+r)//2
        inv_count =inv_count+ mergesortCount(arr,l,m)
        inv_count =inv_count+ mergesortCount(arr,m+1,r)
        inv_count =inv_count+ mergeCount(arr,l,m,r)

    return inv_count

if __name__=="__main__":
    print("count inevrsions:")
    arr=list(map(float,input("Enter atleast 10 numbers: ").split()))
    count =mergesortCount(arr,0,len(arr)-1)
    print("Number of inversions: ",count)