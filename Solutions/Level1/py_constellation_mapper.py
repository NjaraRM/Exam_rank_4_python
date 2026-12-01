#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_constellation_mapper.py                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/30 17:47:33 by lramaros            #+#    #+#            #
#   Updated: 2026/11/30 18:11:58 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def point_matrix(length: int) -> list[list[str]]:
    if length == 0:
        return []
    res: list[list[str]] = []
    for i in range(length):
        line: list[str] = ["." for i in range(length)]
        res.append(line)
    return res


def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    if dim == 0:
        return []
    pts: list[list[str]] = point_matrix(dim)
    for tp in stars:
        x, y = tp
        if (x >= dim) or (y >= dim):
            continue
        pts[y][x] = "*"
    return ["".join(pts[i]) for i in range(dim)]


if __name__ == "__main__":
    print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))
    print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))
    print(constellation_mapper([], 2))
    print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))
    print(constellation_mapper([(0, 0), (5, 5)], 3))
    print(constellation_mapper([(1, 0), (1, 1), (1, 2)], 3))
