def get_all_sublists(lst):
    sublists = [[]]
    for i in range(len(lst)):
        for j in range(i + 1, len(lst) + 1):
            sublists.append(lst[i:j])
    return sorted(sublists, key=len)

test_list = [1, 2, 3]
print(f"All sublists of {test_list}:", get_all_sublists(test_list))
