class Solution:
    def isValid(self, s: str) -> bool:
        pairs = {')': '(', ']': '[', '}': '{'}
        stack = []
        for bracket in s:
            if bracket in "([{":
                stack.append(bracket)
            else:
                if not stack:
                    return False
                last_open = stack.pop()
                expected_open = pairs[bracket]
                if last_open != expected_open:
                    return False
        return not stack
