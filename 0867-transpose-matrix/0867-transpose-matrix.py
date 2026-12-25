class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        res = []

        for j in range(len(matrix[0])):
            row = []
            for i in range(len(matrix)):
                row.append(matrix[i][j])
            res.append(row)

        return res