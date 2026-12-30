class Solution:
    def isValid(self, s: str) -> bool:
        
        bracket_dictionary = {
            ')' : '(',
            ']' : '[',
            '}' : '{'
        }

        stack = []

        for bracket in s:
            if bracket in bracket_dictionary:
                if stack and bracket_dictionary[bracket] == stack[-1]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(bracket)

        return not stack 
