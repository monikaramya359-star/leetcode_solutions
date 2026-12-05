class Solution:
    def resultingString(self, s: str) -> str:
        stack = []

        for ch in s:
            if stack and abs(ord(stack[-1]) - ord(ch)) in (1, 25):
                stack.pop()
            else:
                stack.append(ch)

        return "".join(stack)