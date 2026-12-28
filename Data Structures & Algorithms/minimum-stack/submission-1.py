class MinStack:

    def __init__(self):
        self.stack = []
        self.minValue = float("inf")

    def push(self, val: int) -> None:
        self.stack.append(val)
        self.minValue = min(self.minValue,val)

    def pop(self) -> None:
        self.stack.pop()
        if self.stack == []:
            self.minValue = float("inf")
            return 
        self.minValue = min(self.stack)

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.minValue
