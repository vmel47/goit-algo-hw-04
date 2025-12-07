import random
import timeit
import copy
from merge_sort import merge_sort

def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j+1] = lst[j]
            j -= 1
        lst[j+1] = key
    return lst

def timsort(nums):
    return sorted(nums)

def make_data(n):
    base = [random.randint(0, n) for _ in range(n)]
    return {
        "random": base,
        "sorted": sorted(base),
        "reversed": sorted(base, reverse=True),
    }

def measure(alg, data, repeats=3):
    return timeit.timeit(
        lambda: alg(copy.copy(data)),
        number=repeats
    ) / repeats

def main():
    sizes = [1_000, 5_000, 10_000, 20_000]

    for n in sizes:
        print(f"\n=== n = {n} ===")
        datasets = make_data(n)

        for name, arr in datasets.items():
            print(f"\nDataset: {name}")

            t_timsort = measure(timsort, arr)
            t_merge = measure(merge_sort, arr)
            t_insert = measure(insertion_sort, arr)

            print(f"  Timsort (sorted):      {t_timsort:.6f} s")
            print(f"  Merge sort:            {t_merge:.6f} s")
            print(f"  Insertion sort:        {t_insert:.6f} s")

if __name__ == "__main__":
    main()

# Сортування вставками має квадратичну складність і різко сповільнюється на великих масивах.
# Сортування злиттям стабільно працює за O(n log n) незалежно від типу даних.
# Timsort (вбудований алгоритм Python) виявився найшвидшим завдяки поєднанню вставок і злиття 
# та оптимізації під частково відсортовані дані.
# Тому вбудовані алгоритми сортування Python є найефективнішим практичним вибором.