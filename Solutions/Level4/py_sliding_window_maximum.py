#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_sliding_window_maximum.py                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 08:13:26 by lramaros            #+#    #+#            #
#   Updated: 2026/12/06 17:50:31 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def get_all_sliding_window(nums: list[int], length: int) -> list[list[int]]:
    limit: int = len(nums) - length
    i = 0
    res = []
    while (i <= limit):
        tmp = nums[i: i + length]
        res.append(tmp)
        i += 1
    return res


def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if (len(nums) == 0) or (k <= 0) or (k > len(nums)):
        return []
    res = []
    slds = get_all_sliding_window(nums, k)
    for table in slds:
        res.append(max(table))
    return res


if __name__ == "__main__":
    print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))
    print(sliding_window_maximum([1, 2, 3, 4, 5], 2))
    print(sliding_window_maximum([5, 4, 3, 2, 1], 1))
    print(sliding_window_maximum([1, 2, 3], 3))
    print(sliding_window_maximum([1, 2, 3], 4))
    print(sliding_window_maximum([], 2))
    print(sliding_window_maximum([1, 2, 3], 0))
