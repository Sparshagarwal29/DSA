# divide and merge 
# dive de and conquer
# divide into two halves and merge them in sorted manner
#  it is been used to sort the array after bubble insertion and selection sort as its time complexity is O(nlogn) and space complexity is O(n)  

def merge_sort(arr: list[int]) -> list[int]:
    n = len(arr)
    if n <= 1:
        return arr
    temp = [0] * n  # this is to create a tem arr of the same size as the original array to store the merged result

    def sort_range(left: int, right: int) -> None:
        if left >= right:
            return

        mid = (left + right ) // 2
        sort_range(left, mid)
        sort_range(mid + 1, right)
        if arr[mid] <= arr[mid + 1]:
            return

        merge(left, mid, right)

    def merge(left: int, mid: int, right: int) -> None:
        i, j, k = left, mid + 1, left

        while i <= mid and j <= right:
            if arr[i] <= arr[j]:
                temp[k] = arr[i]
                i += 1
            else:
                temp[k] = arr[j]
                j += 1
            k += 1
        while i <= mid:
            temp[k] = arr[i]
            i += 1
            k += 1

        while j <= right:
            temp[k] = arr[j]
            j += 1
            k += 1
        for idx in range(left, right + 1):
            arr[idx] = temp[idx]

    sort_range(0, n - 1)
    return arr