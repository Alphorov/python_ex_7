def common_elements(a: list[int], b: list[int]):
    return list(set(a).intersection(b))


# Example
a = [1, 2, 3, 4]
b = [3, 4, 5, 6]
print(common_elements(a, b))  # Output: [3, 4]
