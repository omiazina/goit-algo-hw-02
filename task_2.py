from collections import deque

IGNORED_SYMBOLS = {" "}


def normalize_text(text: str) -> str:
    return ''.join(
        ch.lower() for ch in text if ch not in IGNORED_SYMBOLS
    )


def check_palindrome_sequence(sequence: str) -> bool:
    dq = deque(sequence)
    while len(dq) > 1:
        if dq.popleft() != dq.pop():
            return False
    return True


def is_palindrome(text: str) -> bool:
    normalized = normalize_text(text)
    return check_palindrome_sequence(normalized)


EXAMPLES = [
    "level",
    "Racecar",
    "Was it a car or a cat I saw",
    "Hello world"
]

if __name__ == "__main__":
    for e in EXAMPLES:
        print(f"'{e}' -> {is_palindrome(e)}")
