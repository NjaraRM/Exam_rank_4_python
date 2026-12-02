#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_list_intersection_finder.py                       :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/30 18:41:22 by lramaros            #+#    #+#            #
#   Updated: 2026/12/02 08:04:30 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def find_min_index(table: list[int]) -> int:
    index: int = 0
    for i in range(len(table)):
        if table[i] < table[index]:
            index = i
    return index


def sort_list(table: list[int]) -> list[int]:
    if len(table) == 0:
        return []
    if len(table) == 1:
        return table
    res: list[int] = []
    index: int = -1
    element: int = 0
    while (len(table) > 0):
        index = find_min_index(table)
        element = table.pop(index)
        if element not in res:
            res.append(element)
    return res


def find_min_list_index(lists: list[list[int]]) -> int:
    length: int = len(lists)
    if length == 0:
        return (-1)
    i = 1
    res = 0
    while (i < length):
        if len(lists[i]) < len(lists[res]):
            res = i
        i += 1
    return (res)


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
    if len(lists) == 1:
        return lists[0]
    index: list[int] = find_min_list_index(lists)
    inter = lists[index]
    res = [inter[i] for i in range(len(inter))]
    lists.pop(index)
    for i in range(len(inter)):
        if not is_in_all_lists(inter[i], lists):
            index = find_element_index(inter[i], res)
            if index >= 0:
                res.pop(index)
    return (sort_list(res))


if __name__ == "__main__":
    print(list_intersection_finder([[1, 2, 3], [2, 3, 4], [2, 3, 5]]))
    print(list_intersection_finder([[1, 2, 3, 4], [2, 4, 6, 8], [4, 8, 12]]))
    print(list_intersection_finder([[1, 1, 2, 3], [1, 2, 2, 3], [1, 2, 3, 3]]))
    print(list_intersection_finder([[1, 2, 3], [4, 5, 6]]))
    print(list_intersection_finder([]))
    print(list_intersection_finder([[1, 2, 3], []]))
    print(list_intersection_finder([[5]]))
