def are_disjoint(set1: set[int], set2: set[int]) -> bool:

    return set1.isdisjoint(set2)


a = {1, 2, 3}
b = {4, 5, 6}
print(are_disjoint(a, b))  # Output: True
c = {3, 4}
print(are_disjoint(a, c))  # Output: False
