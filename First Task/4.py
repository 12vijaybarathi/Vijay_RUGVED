def selection_sort_string(s):
    arr = list(s)
    n = len(arr)
    for i in range(n-1):
        min_indx = i
        for j in range(i+1, n):
            if arr[j] < arr[min_indx]:
                min_indx = j
        if min_indx != i:
            arr[i], arr[min_indx] = arr[min_indx], arr[i+1]
    return ''.join(arr)
