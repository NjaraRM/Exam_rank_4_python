#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_palindrome_partitioner.py                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/30 19:37:02 by lramaros            #+#    #+#            #
#   Updated: 2026/12/06 17:46:43 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def is_list_of_palindrome(table: list[str]) -> bool:
    for s in table:
        if (len(s) == 0) or (len(s) == 1):
            continue
        rev: str = s[::-1]
        if (rev != s):
            return False
    return True


def get_sub_string(s: str, length: int) -> str:
    if length >= len(s):
        return s[:]
    return s[:length]


def divise_string(s: str, nb: int) -> list[str]:
    if nb <= 0:
        return []
    if nb == 1:
        return [s]
    res = []
    length = len(s) // nb
    for i in range(nb - 1):
        res.append(get_sub_string(s, length))
        s = s[length:]
    res.append(s)
    return res


def palindrome_partitioner(s: str) -> int:
    if len(s) == 0 or len(s) == 1:
        return 0
    tmp = s[:]
    for i in range(len(s) - 1):
        table = divise_string(tmp, i + 1)
        if is_list_of_palindrome(table):
            return i
    return (len(s) - 1)


if __name__ == "__main__":
    print(palindrome_partitioner("aabbaacc"))
    print(palindrome_partitioner("aba"))
    print(palindrome_partitioner("abc"))
