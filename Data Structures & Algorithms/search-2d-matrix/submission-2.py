class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        n = len(matrix[0])
        start, end = 0, len(matrix) * n - 1

        while start <= end:
            mid = (start + end) // 2
            value = matrix[mid // n][mid % n]

            if value == target:
                return True
            elif value < target:
                start = mid + 1
            else:
                end = mid - 1
        return False