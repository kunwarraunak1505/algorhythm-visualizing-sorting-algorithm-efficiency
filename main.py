import matplotlib.pyplot as plt
import random
import time

def bubble_sort(arr):
    n = len(arr)
    for i in range(n-1):
        for j in range(n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr

def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >= 0 and key < arr[j] :
                arr[j + 1] = arr[j]
                j -= 1
        arr[j + 1] = key
    return arr

def merge_sort(arr):
    if len(arr) > 1:
        mid = len(arr)//2
        L = arr[:mid]
        R = arr[mid:]

        merge_sort(L)
        merge_sort(R)

        i = j = k = 0

        while i < len(L) and j < len(R):
            if L[i] < R[j]:
                arr[k] = L[i]
                i += 1
            else:
                arr[k] = R[j]
                j += 1
            k += 1

        while i < len(L):
            arr[k] = L[i]
            i += 1
            k += 1

        while j < len(R):
            arr[k] = R[j]
            j += 1
            k += 1
    return arr


dataset_sizes = [10, 50, 100, 500]
algorithms = [bubble_sort, insertion_sort, merge_sort]
algorithm_names = ["Bubble Sort", "Insertion Sort", "Merge Sort"]

execution_times = {}

for size in dataset_sizes:
    data = random.sample(range(1, 1000), size)
    execution_times[size] = {}
    for i, algo in enumerate(algorithms):
        start_time = time.time()
        algo(data.copy()) #Using copy to avoid modifying original data
        end_time = time.time()
        execution_times[size][algorithm_names[i]] = end_time - start_time


for size, times in execution_times.items():
    plt.figure(figsize=(10, 6))
    plt.bar(times.keys(), times.values())
    plt.title(f"Algorithm Execution Times for Dataset Size: {size}")
    plt.xlabel("Sorting Algorithm")
    plt.ylabel("Execution Time (seconds)")
    plt.show()