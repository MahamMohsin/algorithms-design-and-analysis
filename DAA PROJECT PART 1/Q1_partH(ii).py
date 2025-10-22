def mergeCount(A, left, mid, right):
    n1 = mid - left + 1
    n2 = right - mid
    leftArr = A[left:mid+1]
    rightArr = A[mid+1:right+1]
    i = 0
    j = 0
    k = left
    invCount = 0
    while i < n1 and j < n2:
        if leftArr[i] <= 2 * rightArr[j]:
            A[k] = leftArr[i]
            i += 1
        else:
            invCount += (n1 - i)
            A[k] = rightArr[j]
            j += 1
        k += 1
    while i < n1:
        A[k] = leftArr[i]
        i += 1
        k += 1
    while j < n2:
        A[k] = rightArr[j]
        j += 1
        k += 1
    return invCount

def countInversions(A, left, right):
    invCount = 0
    if left < right:
        mid = (left + right) // 2
        invCount += countInversions(A, left, mid)
        invCount += countInversions(A, mid+1, right)
        invCount += mergeCount(A, left, mid, right)
    return invCount

def countInversionsInArray(A):
    return countInversions(A, 0, len(A)-1)

A = [1, 5, 9, 13, 17, 3, 25, 6, 8, 40]
print("Number of significant inversions:", countInversionsInArray(A))