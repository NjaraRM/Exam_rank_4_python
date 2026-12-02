#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_array_rotation_detector.py                        :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/02 10:56:03 by lramaros            #+#    #+#            #
#   Updated: 2026/12/02 11:04:24 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def rotate_list(table: list) -> list:
    if len(table) == 1:
        return table[:]
    return (table[-1:] + table[:-1])


def array_rotation_detector(arr1: list, arr2: list) -> bool:
    if len(arr1) != len(arr2):
        return False
    if len(arr1) == 0 and len(arr2) == 0:
        return True
    if arr1 == arr2:
        return True
    rev = arr1[:]
    for i in range(len(arr1)):
        rev = rotate_list(rev)
        if rev == arr2:
            return True
    return False


if __name__ == "__main__":
    print(array_rotation_detector([1, 2, 3, 4, 5], [4, 5, 1, 2, 3]))
    print(array_rotation_detector([1, 2, 3, 4, 5], [5, 1, 2, 3, 4]))
    print(array_rotation_detector([1, 2, 3], [3, 2, 1]))
    print(array_rotation_detector([1, 2], [1, 2, 3]))
    print(array_rotation_detector([], []))
