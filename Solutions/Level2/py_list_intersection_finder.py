#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_list_intersection_finder.py                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/30 18:41:22 by lramaros            #+#    #+#            #
#   Updated: 2026/12/06 17:17:58 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def get_min_element(lst: list[int]) -> int:
    index = 0
    for i in range(len(lst)):
        if lst[i] < lst[index]:
            index = i
    return lst.pop(index)


def sort_table(lst: list[int]) -> list[int]:
    if len(lst) == 0 or len(lst) == 1:
        return lst
    res = []
    while (len(lst) > 0):
        res.append(get_min_element(lst))
    return res


def find_min_list_index(lists: list[list[int]]) -> int:
    index = 0
    for i in range(len(lists)):
        if len(lists[i]) < len(lists[index]):
            index = i
    return index


def is_in_all_lists(element: int, lists: list[list[int]]) -> bool:
    for lst in lists:
        if element not in lst:
            return False
    return True


def find_element_index(element: int, table: list[int]) -> int:
    for i in range(len(table)):
        if table[i] == element:
            return i
    return (-1)


def list_intersection_finder(lists: list[list[int]]) -> list[int]:
    if len(lists) == 0:
        return []
    for lst in lists:
        if len(lst) == 0:
            return []
    tmp = lists[:]
    index = find_min_list_index(tmp)
    if len(lists) == 1:
        inter = tmp[0][:]
    else:
        inter = tmp.pop(index)
    res = []
    for element in inter:
        if is_in_all_lists(element, tmp):
            if element not in res:
                res.append(element)
    return (sort_table(res))


if __name__ == "__main__":
    print(list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]]))
    print(list_intersection_finder([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]]))
    print(list_intersection_finder([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]]))
    print(list_intersection_finder([[1, 2, 3], [4, 5, 6]]))
    print(list_intersection_finder([]))
    print(list_intersection_finder([[1, 2, 3], []]))
    print(list_intersection_finder([[5]]))
