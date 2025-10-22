import math
import sys

def closest_pair(arr):
    arr.sort()
    mainDiff=float('inf')
    pair=(None,None)

    for i in range(len(arr)-1):
        diff = abs(arr[i]-arr[i+1])
        if diff<mainDiff:
            mainDiff=diff
            pair=(arr[i],arr[i+1])

    return pair, mainDiff


if __name__=="__main__":
    arr=list(map(float,input("Enter atleast 10 numbers: ").split()))
    pair, distance = closest_pair(arr)
    print(f"Closest pair: {pair} with distance = {distance: .3f}")
    print("Time Complexity: O(nlogn) because of sorting")
    print("Space Complexity: O(n)")
    print("This method is not best for 1D data rather sorting and one simple pass would be enough.")