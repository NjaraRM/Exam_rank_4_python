#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_package_dependancy_resolver.py                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 07:27:04 by lramaros            #+#    #+#            #
#   Updated: 2026/12/02 08:56:01 by lramaros           ###   ########.fr      #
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


def get_in_deg_dict(
    packages: dict[str, list[str]]
) -> tuple[dict[str, list[str]], dict[str, int]]:
    tmp: dict[str, list[str]] = {key: value for key, value in packages.items()}
    res: dict[str, int] = {}
    for key, value in packages.items():
        for dep in value:
            if dep not in tmp:
                index = tmp[key].index(dep)
                tmp[key].pop(index)
        if key not in res:
            res[key] = len(tmp[key])
    return (tmp, res)


def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    if not packages:
        return []
    clean_packages, in_deg = get_in_deg_dict(packages)
    adj_dict: list[str, list[str]] = get_adj_dict(clean_packages)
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
                    if in_deg[node] <= 0:
                        heap_q.append(node)
                        in_deg.pop(node, None)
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
