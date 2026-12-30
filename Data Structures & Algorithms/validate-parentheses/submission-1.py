class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        for i in s:
            if i in ['(','{','[']:
                stack.append(i)
            elif i in [')','}',']']:
                if not stack:
                    return False
                j = stack.pop()
                if j == '(' and i != ')':
                    return False
                elif j == '{' and i != '}':
                    return False
                elif j == '[' and i != ']':
                    return False
        return len(stack) == 0