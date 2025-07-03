stack=[3,4,5]
stack.append(6)
stack.append(7)
stack.append(10)

stack.pop()
print(stack)
stack.pop()
stack.pop()
stack.append(8)
stack.pop()
stack_is_empty = not stack
print(stack)
stack.pop()
stack.pop()
stack.pop()
#print(stack)


if stack_is_empty:
    print("Stack is empty")
else:
    
    print("Stack is not empty")