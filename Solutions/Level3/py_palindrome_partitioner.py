#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_palindrome_partitioner.py                         :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/30 19:37:02 by lramaros            #+#    #+#            #
#   Updated: 2026/11/30 20:15:27 by lramaros           ###   ########.fr      #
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
    if nb == 1:
        return [s]
    length: int = len(s) // nb
    tmp = s[:]
    res: list[str] = []
    while (len(res) < nb - 1):
        res.append(get_sub_string(tmp, length))
        tmp = tmp[length:]
    res.append(tmp)
    return res


def palindrome_partitioner(s: str) -> int:
    res: int = 1
    length: int = len(s)
    while (res < length):
        tmp = divise_string(s, res)
        if is_list_of_palindrome(tmp):
            return (res - 1)
        res += 1
    return (res - 1)


if __name__ == "__main__":
    print(palindrome_partitioner("aabbaacc"))
    print(palindrome_partitioner("aba"))
    print(palindrome_partitioner("abc"))
