# Longest Valid Parentheses

## Description

This project contains a Python solution to find the length of the longest valid (well-formed) parentheses substring in a given string.

The input string contains only the characters '(' and ')'. The program returns the length of the longest valid parentheses substring.

## Approach

The solution uses a stack to keep track of the indices of parentheses.

- Initialize the stack with `-1` as the base index.
- Push the index of every opening parenthesis `(` onto the stack.
- For every closing parenthesis `)`, pop the top element.
- If the stack becomes empty, push the current index as the new base.
- Otherwise, calculate the length of the current valid substring and update the maximum length.

## Time Complexity

- **Time:** O(n)
- **Space:** O(n)

## Example

### Input
```
s = "(()"
```

### Output
```
2
```

### Input
```
s = ")()())"
```

### Output
```
4
```

### Input
```
s = ""
```

### Output
```
0
```

## How to Run

1. Clone the repository.
2. Navigate to the project directory.
3. Run the Python file:

```bash
python solution.py
```

## Author

Aryan Katiyar
