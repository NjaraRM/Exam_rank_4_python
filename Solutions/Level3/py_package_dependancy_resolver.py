#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_package_dependancy_resolver.py                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 07:27:04 by lramaros            #+#    #+#            #
#   Updated: 2026/12/01 08:11:36 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def get_min_element(lists: list[str]) -> str:
    if len(lists) == 1:
        return lists.pop(0)
    res: int = 0
    i: int = 0
    while (i < len(lists)):
        if lists[i].lower() < lists[res].lower():
            res = i
        i += 1
    return lists.pop(res)


def get_adj_dict(packages: dict[str, list[str]]) -> dict[str, list[str]]:
    res: dict[str, list[str]] = {}
    for key, value in packages.items():
        for dep in value:
            if dep not in res:
                res[dep] = [key]
            else:
                res[dep].append(key)
    return res


def get_in_deg_dict(packages: dict[str, list[str]]) -> dict[str, int]:
    res: dict[str, int] = {}
    for key, value in packages.items():
        if key not in res:
            res[key] = len(value)
    return res


def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    if not packages:
        return []
    in_deg: dict[str, int] = get_in_deg_dict(packages)
    adj_dict: list[str, list[str]] = get_adj_dict(packages)
    packages_nb: int = len(in_deg)
    heap_q: list[str] = []
    res: list[str] = []
    for key, value in in_deg.items():
        if value == 0:
            heap_q.append(key)
    while (len(heap_q) > 0):
        lawyer: list[str] = heap_q[:]
        heap_q = []
        while (len(lawyer) > 0):
            next_package: str = get_min_element(lawyer)
            res.append(next_package)
            neighbors: list[str] = adj_dict.get(next_package, [])
            for node in neighbors:
                if node in in_deg:
                    in_deg[node] -= 1
                    if in_deg[node] == 0:
                        heap_q.append(node)
    if len(res) == packages_nb:
        return res
    return []


if __name__ == "__main__":
    print(
        package_dependency_resolver(
            {"app": ["database"], "database": ["driver"], "driver": []}
            )
    )

    print(
        package_dependency_resolver(
            {"A": [], "B": ["A"], "C": ["A", "B"]}
        )
    )

    print(package_dependency_resolver({}))

    print(package_dependency_resolver({"X": ["Y"], "Y": ["X"]}))

    print(
        package_dependency_resolver(
            {"web": [], "api": [], "frontend": ["web"], "backend": ["api"]}
        )
    )
