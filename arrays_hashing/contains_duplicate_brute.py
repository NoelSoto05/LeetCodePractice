def contains_dupe_brute(nums):

    for i in range(len(nums)):

        current = nums[i]

        for j in range(i+1, len(nums)):

            if current == nums[j]:
                return True

    return False


print(contains_dupe_brute([1, 2, 3, 1]))
print(contains_dupe_brute([1, 2, 3, 4]))
