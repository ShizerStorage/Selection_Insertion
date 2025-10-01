def insertion_sort_counts(arr):
    a = arr.copy()
    n = len(a)
    comparisons = 0
    assignments = 0
    for i in range(1, n):
        key = a[i]
        assignments += 1  # key = a[i]
        j = i - 1
        assignments += 1  # j = i - 1
        while j >= 0 and a[j] > key:
            comparisons += 1  # a[j] > key (ітерація while, коли true)
            a[j + 1] = a[j]
            assignments += 1  # зсув
            j -= 1
            assignments += 1  # зменшення j (рахуємо як присвоєння)
        if j >= 0:
            comparisons += 1  # додаткове порівняння, коли while завершується через false
        a[j + 1] = key
        assignments += 1  # вставка key
    return a, comparisons, assignments

input_list = [50, 80, 19, 86, 35, 7, 60, 48, 51]
ins_sorted, ins_comp, ins_assign = insertion_sort_counts(input_list)

print("  Відсортований список:", ins_sorted)
print("  Кількість порівнянь:", ins_comp)
print("  Кількість присвоєнь:", ins_assign)
print("  Сумарно (порівняння + присвоєння):", ins_comp + ins_assign)