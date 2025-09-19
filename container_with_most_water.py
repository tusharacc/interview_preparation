'''
Code Container With Most Water in Python (or your language of choice).
Test with at least 3 cases, including:
[1,8,6,2,5,4,8,3,7] → expect 49
[1,1] → expect 1
[4,3,2,1,4] → expect 16
'''

from typing import List

def main(heights: List[int]) -> int:
    left: int = 0
    right: int = len(heights) - 1
    max_area: int = 0
    while left < right:
        area = min(heights[left], heights[right]) * (right - left)
        max_area = max(max_area, area)
        if heights[left] < heights[right]:
            left += 1
        else:
            right -= 1
    return max_area

if __name__ == "__main__":
    test_cases = [
        ([1,8,6,2,5,4,8,3,7], 49),
        ([1,1], 1),
        ([4,3,2,1,4], 16),
    ]
    
    for i, (heights, expected) in enumerate(test_cases):
        result = main(heights)
        assert result == expected, f"Test case {i+1} failed: expected {expected}, got {result}"
        print(f"Test case {i+1} passed: got {result}")