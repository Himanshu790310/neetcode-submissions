class Solution:
    def convertToTitle(self, columnNumber: int) -> str:
        #c = 1
        alpha = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
        '''d = {}
        for i in alpha:
            d[i] = c
            c += 1'''
        def xyz(x):
            if x <= 26:
                return [x] 
            else:
                i = x % 26
                x = x//26 
            return xyz(x) + [i]
        s = ''
        l = xyz(columnNumber)
        for i in l:
            s += alpha[i-1]
        return s