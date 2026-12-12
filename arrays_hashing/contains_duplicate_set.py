def contains_dupe_set(nums):

    seen = set()

    for num in nums:

        if num in seen:
            return True

        seen.add(num)

    return False


print(contains_dupe_set([1, 2, 3, 1]))
print(contains_dupe_set([1, 2, 3, 4]))


def contains_dupe_set_oneline(nums):

    seen = set(nums)

    return len(seen) != len(nums)


print(contains_dupe_set_oneline([1, 2, 3, 1]))
print(contains_dupe_set_oneline([1, 2, 3, 4]))
