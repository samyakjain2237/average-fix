def average(nums):
    if not nums:
        raise ValueError("List is empty")
    total = 0
    for n in nums:
        total += n
    return total / len(nums)
