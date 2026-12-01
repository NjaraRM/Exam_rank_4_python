#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_array_rotation_detector.py                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/30 17:34:48 by lramaros            #+#    #+#            #
#   Updated: 2026/11/30 17:45:55 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def rotate_array(table: list) -> list:
    length: int = len(table)
    if length == 0:
        return []
    if length == 1:
        return table
    res: list = table[-1:] + table[0:length - 1]
    return res


def array_rotation_detector(arr1: list, arr2: list) -> bool:
    length1: int = len(arr1)
    length2: int = len(arr2)
    if length1 != length2:
        return False
    if (length1 == 0) and (length2 == 0):
        return True
    rot: list = arr1
    for i in range(length1):
        rot = rotate_array(rot)
        if rot == arr2:
            return True
    return False


if __name__ == "__main__":
    print(array_rotation_detector([1, 2, 3, 4, 5], [4, 5, 1, 2, 3]))
    print(array_rotation_detector([1, 2, 3, 4, 5], [5, 1, 2, 3, 4]))
    print(array_rotation_detector([1, 2, 3], [3, 2, 1]))
    print(array_rotation_detector([1, 2], [1, 2, 3]))
    print(array_rotation_detector([], []))
