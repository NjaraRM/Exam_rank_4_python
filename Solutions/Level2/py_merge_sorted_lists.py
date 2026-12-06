#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_merge_sorted_lists.py                             :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/30 19:03:29 by lramaros            #+#    #+#            #
#   Updated: 2026/12/06 17:21:44 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def get_next_element(lists: list[list[int]]) -> int:
    index = 0
    for i in range(len(lists)):
        if lists[i][0] < lists[index][0]:
            index = i
    res = lists[index].pop(0)
    if len(lists[index]) == 0:
        lists.pop(index)
    return res


def merge_sorted_lists(lists: list[list[int]]) -> list[int]:
    if len(lists) == 0:
        return []
    tmp = lists[:]
    for lst in lists:
        if len(lst) == 0:
            index = tmp.index(lst)
            tmp.pop(index)
    if len(tmp) == 0:
        return []
    res = []
    while (len(tmp) > 0):
        res.append(get_next_element(tmp))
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
