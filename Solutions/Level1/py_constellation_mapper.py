#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_constellation_mapper.py                           :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/11/30 17:47:33 by lramaros            #+#    #+#            #
#   Updated: 2026/12/06 17:08:57 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def point_matrix(dim: int) -> list[list[str]]:
    res = []
    for i in range(dim):
        line = ["." for i in range(dim)]
        res.append(line)
    return res


def constellation_mapper(stars: list[tuple[int, int]], dim: int) -> list[str]:
    if dim <= 0:
        return []
    matrix = point_matrix(dim)
    for coord in stars:
        x, y = coord
        if (x >= dim) or (y >= dim) or (x < 0) or (y < 0):
            continue
        matrix[y][x] = "*"
    return ["".join(matrix[i]) for i in range(dim)]


if __name__ == "__main__":
    print(constellation_mapper([(0, 0), (1, 1), (2, 2)], 3))
    print(constellation_mapper([(1, 1), (0, 1), (2, 1), (1, 0), (1, 2)], 3))
    print(constellation_mapper([], 2))
    print(constellation_mapper([(0, 0), (0, 0), (1, 1)], 2))
    print(constellation_mapper([(0, 0), (5, 5)], 3))
    print(constellation_mapper([(1, 0), (1, 1), (1, 2)], 3))
