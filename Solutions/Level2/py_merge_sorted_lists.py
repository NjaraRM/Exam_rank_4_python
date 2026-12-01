#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_merge_sorted_lists.py                             :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/30 19:03:29 by lramaros            #+#    #+#            #
#   Updated: 2026/11/30 19:28:56 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def find_list_min_index(lists: list[list[int]]) -> int:
    length: int = len(lists)
    res: int = -1
    for i in range(length):
        if len(lists[i]) != 0:
            res = i
            break
    if res < 0:
        return res
    for i in range(length):
        if len(lists[i]) == 0:
            continue
        if lists[i][0] < lists[res][0]:
            res = i
    return res


def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    if len(lists) == 0:
        return []
    if len(lists) == 1:
        return lists[0][:]
    tmp: list[list[int]] = lists[:]
    res: list[int] = []
    while (len(tmp) > 0):
        index = find_list_min_index(tmp)
        if index < 0:
            break
        res.append(tmp[index].pop(0))
        if len(tmp[index]) == 0:
            tmp.pop(index)
    return res


if __name__ == "__main__":
    print(merge_sorted_lists([[1, 3, 5], [2, 4, 6]]))
    print(merge_sorted_lists([[1, 5, 9], [2, 3, 8], [4, 6, 7]]))
    print(merge_sorted_lists([[5], [1, 3], [2, 4]]))
    print(merge_sorted_lists([[1, 1, 2], [2, 3, 3]]))
    print(merge_sorted_lists([[], [1, 2, 3]]))
    print(merge_sorted_lists([[]]))
    print(merge_sorted_lists([[-5, -1, 0], [-3, 2, 4]]))
    print(merge_sorted_lists([[10], [10], [10]]))
