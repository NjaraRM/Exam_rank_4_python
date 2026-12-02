#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_package_dependency_resolver.py                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/02 14:50:39 by lramaros            #+#    #+#            #
#   Updated: 2026/12/02 15:27:03 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #


def get_min_in_heap(heap_q: list[str]) -> str:
    index = 0
    for i in range(len(heap_q)):
        if heap_q[i].lower() < heap_q[index].lower():
            index = i
    return heap_q.pop(index)


def get_in_deg_dict(
    packages: dict[str, list[str]]
) -> tuple[dict[str, list[str]], dict[str, int]]:
    tmp = {key: value for key, value in packages.items()}
    in_deg = {}
    for key, value in packages.items():
        for dep in value:
            if dep not in tmp:
                tmp[key].pop(tmp[key].index(dep))
        in_deg[key] = len(tmp[key])
    return (tmp, in_deg)


def get_adj_dict(packages: dict[str, list[str]]) -> dict[str, list[str]]:
    res = {}
    for key, value in packages.items():
        for dep in value:
            if dep not in res:
                res[dep] = [key]
            else:
                res[dep].append(key)
    return res


def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    if len(packages) == 0:
        return []
    clean_packages, in_deg = get_in_deg_dict(packages)
    adj_dict = get_adj_dict(clean_packages)
    length = len(in_deg)
    heap_q = []
    res = []
    for node, value in in_deg.items():
        if value == 0:
            heap_q.append(node)
    while (len(heap_q) > 0):
        lawyer = heap_q
        heap_q = []
        while (len(lawyer) > 0):
            next_node = get_min_in_heap(lawyer)
            res.append(next_node)
            neighbors = adj_dict.pop(next_node, [])
            for node in neighbors:
                in_deg[node] -= 1
                if in_deg[node] <= 0:
                    heap_q.append(node)
    if len(res) == length:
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
