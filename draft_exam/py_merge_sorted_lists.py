#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_merge_sorted_lists.py                             :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/02 11:29:20 by lramaros            #+#    #+#            #
#   Updated: 2026/12/02 11:38:26 by lramaros           ###   ########.fr      #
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
    tmp = lists[:]
    for i in range(len(lists)):
        if len(lists[i]) == 0:
            tmp.pop(tmp.index(lists[i]))
    res = []
    while (len(tmp) > 0):
        res.append(get_next_element(tmp))
    return res

if __name__ == "__main__":
    print(merge_sorted_lists([[1, 3, 5], [2, 4, 6]]))
    