class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        m = len(matrix)
        n = len(matrix[0])

        start = 0
        end = m * n - 1

        while start <= end:
            mid = (start + end) // 2
            row, col = divmod(mid, n)
            value = matrix[row][col]

            if value == target:
                return True
            elif value < target:
                start = mid + 1
            else:
                end = mid - 1

        return False