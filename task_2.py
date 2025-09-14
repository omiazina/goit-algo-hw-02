from collections import deque

def is_palindrome(text: str) -> bool:
    cleaned = text.replace(" ", "").lower()
    dq = deque(cleaned)

    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True


examples = [
    "level",
    "Racecar",
    "Was it a car or a cat I saw",
    "Hello world"
]

for e in examples:
    print(f"'{e}' -> {is_palindrome(e)}")
