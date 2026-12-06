#!/usr/bin/env python3
# ########################################################################### #
#   shebang: 1                                                                #
#                                                          :::      ::::::::  #
#   py_package_dependancy_resolver.py                    :+:      :+:    :+:  #
#                                                      +:+ +:+         +:+    #
#   By: lramaros <lramaros@student.42antananarivo.   +#+  +:+       +#+       #
#                                                  +#+#+#+#+#+   +#+          #
#   Created: 2026/12/01 07:27:04 by lramaros            #+#    #+#            #
#   Updated: 2026/12/06 17:36:02 by lramaros           ###   ########.fr      #
#                                                                             #
# ########################################################################### #

def get_in_deg(
    packages: dict[str, list[str]]
) -> tuple[dict[str, list[str]], dict[str, int]]:
    cleaned_packages = {key: value for key, value in packages.items()}
    in_dict = {}
    for key, value in packages.items():
        for package in value:
            if package not in cleaned_packages:
                index = cleaned_packages[key].index(package)
                cleaned_packages[key].pop(index)
        in_dict[key] = len(cleaned_packages[key])
    return (cleaned_packages, in_dict)


def get_adj_dict(packages: dict[str, list[str]]) -> dict[str, list[str]]:
    res = {}
    for key, value in packages.items():
        for package in value:
            if package not in res:
                res[package] = [key]
            else:
                res[package].append(key)
    return res


def get_min_in_heap(heap_q: list[str]) -> str:
    index = 0
    for i in range(len(heap_q)):
        if heap_q[i].lower() < heap_q[index].lower():
            index = i
    return heap_q.pop(index)


def package_dependency_resolver(packages: dict[str, list[str]]) -> list[str]:
    if len(packages) == 0:
        return []
    cleaned_packages, in_deg = get_in_deg(packages)
    adj_dict = get_adj_dict(cleaned_packages)
    length = len(in_deg)
    heap_q = []
    for key, value in in_deg.items():
        if value == 0:
            heap_q.append(key)
    res = []
    while (len(heap_q) > 0):
        lawyer = heap_q
        heap_q = []
        while (len(lawyer) > 0):
            next_package = get_min_in_heap(lawyer)
            res.append(next_package)
            neighbours = adj_dict.get(next_package, [])
            for node in neighbours:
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
