def Remove_Duplicates(nums):
    k = 0
    current_number = None

    for i in range(len(nums) - 1):
        current_number = nums[i]
        next_number = nums[i + 1]
        while next_number != None and current_number == next_number:
            nums.pop(next_number)
        k += 1

    return k
