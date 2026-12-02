#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_sliding_window_maximum.py                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/02 15:50:10 by lramaros            #+#    #+#            #
#   Updated: 2026/12/02 16:02:20 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def get_all_sliding_window(nums: list[int], length: int) -> list[list[int]]:
    i = 0
    res = []
    while (i + length <= len(nums)):
        res.append(nums[i: i + length])
        i += 1
    return res


def sliding_window_maximum(nums: list[int], k: int) -> list[int]:
    if (len(nums) == 0) or (k <= 0) or (k > len(nums)):
        return []
    if len(nums) == 1:
        return nums
    table = get_all_sliding_window(nums, k)
    res = []
    for tb in table:
        res.append(max(tb))
    return res


if __name__ == "__main__":
    print(sliding_window_maximum([1, 3, -1, -3, 5, 3, 6, 7], 3))
    print(sliding_window_maximum([1, 2, 3, 4, 5], 2))
    print(sliding_window_maximum([5, 4, 3, 2, 1], 1))
    print(sliding_window_maximum([1, 2, 3], 3))
    print(sliding_window_maximum([1, 2, 3], 4))
    print(sliding_window_maximum([], 2))
    print(sliding_window_maximum([1, 2, 3], 0))
