def remove_duplicates(seq: list[int]) -> list[int]:
    return sorted(set(seq))


nums = [1, 2, 2, 3, 4, 3, 5]
print(remove_duplicates(nums))  # Output: [1, 2, 3, 4, 5]
