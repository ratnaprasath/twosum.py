def two_sum(nums, target):
    """
    Return indices of the two numbers such that they add up to target.

    Args:
        nums (list[int]): list of integers
        target (int): target sum

    Returns:
        list[int]: two indices [i, j] with i < j

    Raises:
        ValueError: if no valid pair exists
    Complexity:
        Time: O(n), Space: O(n)
    """
    seen = {}  # value -> index
    for i, num in enumerate(nums):
        comp = target - num
        if comp in seen:
            return [seen[comp], i]
        seen[num] = i
    raise ValueError("No two sum solution")


if __name__ == "__main__":
    # quick smoke tests
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    print("All smoke tests passed.")
