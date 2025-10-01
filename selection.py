def selection_sort_counts(arr):
    a = arr.copy()
    n = len(a)
    comparisons = 0
    assignments = 0
    for i in range(n - 1):
        min_index = i
        assignments += 1  # min_index = i
        for j in range(i + 1, n):
            comparisons += 1  # порівняння a[j] < a[min_index]
            if a[j] < a[min_index]:
                min_index = j
                assignments += 1  # min_index = j
        comparisons += 1  # перевірка min_index != i перед обміном
        if min_index != i:
            a[i], a[min_index] = a[min_index], a[i]
            assignments += 3  # обмін рахується як 3 присвоєння
    return a, comparisons, assignments


input_list = [50, 80, 19, 86, 35, 7, 60, 48, 51]
sel_sorted, sel_comp, sel_assign = selection_sort_counts(input_list)

print("  Відсортований список:", sel_sorted)
print("  Кількість порівнянь:", sel_comp)
print("  Кількість присвоєнь:", sel_assign)
print("  Сумарно (порівняння + присвоєння):", sel_comp + sel_assign)


