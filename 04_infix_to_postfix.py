"""Group C-1: Convert infix to postfix and evaluate it using a stack.

Input: single-digit operands, operators + - * / ^ and brackets.
Sample: 2+3*4-(8/2)  ->  234*+82/-  ->  10
"""


def priority(op):
    return {"^": 3, "*": 2, "/": 2, "+": 1, "-": 1}.get(op, 0)


def to_postfix(infix):
    stack = []
    postfix = ""
    for ch in infix:
        if ch.isdigit():
            postfix += ch
        elif ch == "(":
            stack.append(ch)
        elif ch == ")":
            while stack[-1] != "(":
                postfix += stack.pop()
            stack.pop()
        else:
            # ^ is right associative, so equal priority stays on the stack
            while stack and (priority(stack[-1]) > priority(ch) or
                             (priority(stack[-1]) == priority(ch) and ch != "^")):
                postfix += stack.pop()
            stack.append(ch)
    while stack:
        postfix += stack.pop()
    return postfix


def evaluate(postfix):
    stack = []
    for ch in postfix:
        if ch.isdigit():
            stack.append(int(ch))
            continue
        b = stack.pop()
        a = stack.pop()
        if ch == "+":
            stack.append(a + b)
        elif ch == "-":
            stack.append(a - b)
        elif ch == "*":
            stack.append(a * b)
        elif ch == "/":
            stack.append(int(a / b))
        elif ch == "^":
            stack.append(a ** b)
    return stack.pop()


infix = input("Enter infix expression: ").replace(" ", "")
postfix = to_postfix(infix)
print("Postfix:", postfix)
print("Result:", evaluate(postfix))
