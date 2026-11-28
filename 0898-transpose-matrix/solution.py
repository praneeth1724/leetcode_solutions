class Solution:
    def transpose(self, matrix: list[list[int]]) -> list[list[int]]:
        n = len(matrix)
        m=len(matrix[0])
        tMat = [[0 for _ in range(n)] for _ in range(m)]
        for i in range(n):
            for j in range(m):
                tMat[j][i] = matrix[i][j]
        return tMat
       
