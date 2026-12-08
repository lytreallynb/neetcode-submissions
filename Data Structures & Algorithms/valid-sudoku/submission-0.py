class Solution:
    def isValidSudoku(self, board: List[List[str]]) -> bool:
        i = 0 
        j = 0
        n = len(board[0])

        # blank? --> "."

        # horizonal line
        for i in range(n):
            seen = set()
            for j in range(n):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])

        # vertical line
        for j in range(n):
            seen = set()
            for i in range(n):
                if board[i][j] == ".":
                    continue
                if board[i][j] in seen:
                    return False
                seen.add(board[i][j])

        # 3*3 grid
        for start_row in range(0, n, 3):
            for start_col in range(0, n, 3):
                seen = set()
                for i in range(start_row, start_row + 3):
                    for j in range(start_col, start_col + 3):
                        if board[i][j] == ".":
                            continue
                        if board[i][j] in seen:
                            return False
                        seen.add(board[i][j])

        return True