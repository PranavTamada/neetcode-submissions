class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for token in tokens:
            if token not in ['+','-','*','/']:
                stack.append(int(token))
            else:
                match token:
                    case "+":
                        res = stack.pop()+stack.pop()
                        stack.append(res)
                    case "-":
                        first = stack.pop()
                        second = stack.pop()
                        stack.append(second-first)
                    case "*":
                        first = stack.pop()
                        second = stack.pop()
                        stack.append(first*second)
                    case "/":
                        sec = stack.pop()
                        first = stack.pop()
                        stack.append(int(first/sec))
        return stack[0]
                    