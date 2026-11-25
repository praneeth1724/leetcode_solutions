class Solution:
    def isValid(self, s: str) -> bool:
        empty = []
        pairs = {"}":"{","]":"[",")":"("}
        for char in s:   
            if char in "{([":
                    empty.append(char)
            else:
                if empty and pairs.get(char) == empty[-1]:
                        empty.pop()
                else:
                        return False
        if not empty:
            return True
        else:
            return False
    
             
