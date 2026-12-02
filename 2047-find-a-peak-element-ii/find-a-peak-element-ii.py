class Solution:
    def findPeakGrid(self, mat: List[List[int]]) -> List[int]:
        rows, cols = len(mat), len(mat[0])

        top, bottom = 0, rows - 1

        while top <= bottom:
            mid = (top + bottom) // 2

            col = max(range(cols), key=lambda c: mat[mid][c])

            up = mat[mid - 1][col] if mid > 0 else -1
            down = mat[mid + 1][col] if mid < rows - 1 else -1

            if mat[mid][col] > up and mat[mid][col] > down:
                return [mid, col]
            elif mat[mid][col] < down:
                top = mid + 1
            else:
                bottom = mid - 1