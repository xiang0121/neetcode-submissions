class Solution:
    def isValid(self, s: str) -> bool:
        stack = []
        s = list(s)

        if len(s) == 1:
            return False
        mapping = {'(':')', '[':']', '{':'}'}
        while s != []:
            c = s.pop(0)
            if c == '(' or c == '[' or c == '{':
                stack.append(c)
            else:
                if stack == []:
                    return False
                left = stack.pop()
                if mapping.get(left) != c:
                    return False
        if stack != []:
            return False
        return True