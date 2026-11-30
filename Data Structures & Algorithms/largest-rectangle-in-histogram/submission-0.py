class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0
        for index, height in enumerate(heights):
            start = index
            while stack and stack[-1][1] > height:
                pre_index, pre_height = stack.pop()
                area = (index - pre_index) * pre_height
                max_area = max(area, max_area)
                start = pre_index

            stack.append((start, height))
        
        for start, height in stack:
            area = (len(heights) - start) * height
            max_area = max(area, max_area)
        return max_area
