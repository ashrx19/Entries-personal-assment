def second_largest(nums):

    #print(nums)
    nums = set(nums)

    #print(nums)

    if len(nums) < 2:
        return -1

    max_value = max(nums)
    nums.remove(max_value)
    return max(nums)


print(second_largest([3, 1, 4, 1, 5, 9, 2, 6]))


