
def two_sum_dict(nums, target):

    rack = {}

    for i, num in enumerate(nums):
        need = target - num

        if need in rack:
            return [rack[need], i]
        rack[num] = i

    return None


print(two_sum_dict([3, 5], 6))
print(two_sum_dict([1, 2, 3, 4], 7))
print(two_sum_dict([2, 7, 11, 15], 9))
