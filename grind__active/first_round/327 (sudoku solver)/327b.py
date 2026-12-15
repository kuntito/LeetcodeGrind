class Solution:
    def solveSudoku(self, board: list[list[str]]) -> None:
        """
        Do not return anything, modify board in-place instead.
        """
        self.explore(0,0, board)
        
    def explore(self, sri, sci, board):
        rows, cols = len(board), len(board[0])
        
        for ri in range(sri, rows):
            for ci in range(sci, cols):
                val = board[ri][ci]
                
                if val.isdigit():
                    continue
                
                options = self.getOptions(ri, ci, board)
                
                for op in options:
                    board[ri][ci] = op
                    if self.explore(sri, sci, board):
                        return True
                board[ri][ci] = '.'
                return False
                
        return True
    
    
    def getOptions(self, sri, sci, board):
        takenNumbers = set()
        
        self.fillWithRowNumbers(sri, board, takenNumbers)
        self.fillWithColNumbers(sci, board, takenNumbers)
        self.fillWithGridNumbers(sri, sci, board, takenNumbers)
        
        options = []
        for i in range(1, 10):
            i_str = str(i)
            if i_str in takenNumbers: continue
            options.append(i_str)
            
        return options
    
    def fillWithRowNumbers(self, sri, board, takenNumbers):
        for val in board[sri]:
            if val.isdigit():
                takenNumbers.add(val)
                
    def fillWithColNumbers(self, sci, board, takenNumbers):
        for ri in range(0, len(board)):
            val = board[ri][sci]
            if val.isdigit():
                takenNumbers.add(val)

    def fillWithGridNumbers(self, sri, sci, board, takenNumbers):
        subGridRow = sri // 3
        subGridCol = sci // 3
        
        sub_sri = subGridRow * 3
        sub_sci = subGridCol * 3
        
        for ri in range(sub_sri, sub_sri + 3):
            for ci in range(sub_sci, sub_sci + 3):
                val = board[ri][ci]
                if val.isdigit():
                    takenNumbers.add(val)
                    
arr = [
    [
        ["5","3",".",".","7",".",".",".","."],
        ["6",".",".","1","9","5",".",".","."],
        [".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],
        ["4",".",".","8",".","3",".",".","1"],
        ["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],
        [".",".",".","4","1","9",".",".","5"],
        [".",".",".",".","8",".",".","7","9"]
    ],
]
foo = arr[-1]
sol = Solution()
sol.solveSudoku(foo)

for row in foo:
    print(row)