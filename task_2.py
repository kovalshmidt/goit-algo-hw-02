from collections import deque


def palindrome(input: str) -> bool:
    value = input.lower().replace(" ", "")
    the_dequeue = deque(value)

    while (True):
        size = len(the_dequeue)
        if size == 1 or size == 0:
            return True

        first = the_dequeue.popleft()
        last = the_dequeue.pop()

        if first != last:
            return False


# Test
print(palindrome("mammam"))
print(palindrome("12321 "))
print(palindrome("1 23321"))
print(palindrome("1 23421"))
