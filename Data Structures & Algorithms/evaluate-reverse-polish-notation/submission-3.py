class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def isOperator(token):
            if token == "+" or token == "-" or token == "*" or token == "/":
                return True
        stack = []
        while tokens != []:
            t = tokens.pop(0)
            if not isOperator(t):
                stack.append(t)
            else:
                op2 = int(stack.pop())
                op1 = int(stack.pop())
                if t == "+":
                    tmp = op1 + op2
                elif t == "-":
                    tmp = op1 - op2
                elif t == "*":
                    tmp = op1 * op2
                elif t == "/":
                    tmp = int(op1 / op2)
                stack.append(str(tmp))
        return int(stack[-1])