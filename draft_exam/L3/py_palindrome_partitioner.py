#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_palindrome_partitioner.py                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/02 15:30:07 by lramaros            #+#    #+#            #
#   Updated: 2026/12/02 15:47:06 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def is_list_of_palindrome(table: list[str]) -> bool:
    if len(table) == 0:
        return True
    for src in table:
        if len(src) == 1:
            continue
        rev = src[::-1]
        if rev != src:
            return False
    return True


def get_substring(s: str, length: int) -> str:
    if length >= len(s):
        return s[:]
    return s[:length]


def divise_string(s: str, nb: int) -> list[str]:
    if nb <= 0:
        return []
    if nb == 1:
        return [s[:]]
    res = []
    length = len(s) // nb
    for i in range(nb - 1):
        res.append(get_substring(s, length))
        s = s[length:]
    res.append(s)
    return res


def palindrome_partitioner(s: str) -> int:
    if len(s) == 0 or len(s) == 1:
        return 0
    i = 1
    while (i < len(s)):
        tmp = s[:]
        lst = divise_string(tmp, i)
        if is_list_of_palindrome(lst):
            return (i - 1)
        i += 1
    return (i - 1)


if __name__ == "__main__":
    print(palindrome_partitioner("abacccc"))
    print(palindrome_partitioner("aba"))
    print(palindrome_partitioner("abc"))
