"""
My solution for Day 1 Part 1 of Advent of Code 2026
"""
import math

file_name = 'input.txt'
id_occurrences = {}

with open(file_name, 'r', encoding="utf-8") as file:
    for line in file:
        container_id = int(line.strip())
        if container_id in id_occurrences:
            id_occurrences[container_id] = id_occurrences.get(container_id, 0) + 1
        else:
            id_occurrences[container_id] = 1

# https://openpython.org/articles/python-sort-dictionary-by-value
sorted_ids = dict(sorted(id_occurrences.items(), key=lambda item: item[1], reverse=True))

most_common = list(sorted_ids.keys())[:3]

solution = math.prod(most_common)
print(solution)
