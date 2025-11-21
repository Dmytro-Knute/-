#this is for test.
# Сортування бульбашкою
def bubble_sort(arr):
    n = len(arr)
    result = arr.copy()
    for i in range(n):
        for j in range(0, n - i - 1):
            if result[j] > result[j + 1]:
                result[j], result[j + 1] = result[j + 1], result[j]  # обмін
    return result


# Сортування вибором
def selection_sort(arr):
    result = arr.copy()
    n = len(result)
    for i in range(n):
        min_idx = i
        for j in range(i + 1, n):
            if result[j] < result[min_idx]:
                min_idx = j
        result[i], result[min_idx] = result[min_idx], result[i]
    return result


# Сортування вставкою
def insertion_sort(arr):
    result = arr.copy()
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and key < result[j]:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


# Приклад використання (можеш прибрати для здачі)
if __name__ == "__main__":
    data = [5, 2, 9, 1, 5, 6]
    print("Bubble sort:", bubble_sort(data))
    print("Selection sort:", selection_sort(data))
    print("Insertion sort:", insertion_sort(data))
