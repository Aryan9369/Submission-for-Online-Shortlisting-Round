def longestValidParentheses(s):
    stack = [-1]
    longest = 0

    for i in range(len(s)):
        if s[i] == '(':
            stack.append(i)
        else:
            stack.pop()

            if len(stack) == 0:
                stack.append(i)
            else:
                current = i - stack[-1]
                if current > longest:
                    longest = current

    return longest


# Test cases
print(longestValidParentheses("(()"))      # 2
print(longestValidParentheses(")()())"))   # 4
print(longestValidParentheses(""))         # 0
