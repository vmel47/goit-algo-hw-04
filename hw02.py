from merge_sort import merge

def merge_k_lists(lists):
    if not lists:
        return []

    merged = lists[0]
    for i in range(1, len(lists)):
        merged = merge(merged, lists[i])

    return merged

lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
# lists = [[1, 4, 5], [1, 3, 4], [2, 6], [22, 65], [1, 2]]
merged_list = merge_k_lists(lists)
print("Відсортований список:", merged_list)
