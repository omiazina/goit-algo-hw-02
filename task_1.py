import queue
import random
import time

MIN_REQUESTS = 1
MAX_REQUESTS = 3
SLEEP_SECONDS = 1

requests_queue = queue.Queue()
request_id = 1


def generate_single_request() -> str:
    global request_id
    request = f"Заявка №{request_id}"
    request_id += 1
    return request


def generate_requests():
    count = random.randint(MIN_REQUESTS, MAX_REQUESTS)
    for _ in range(count):
        request = generate_single_request()
        requests_queue.put(request)
        print(f"Згенеровано: {request}")
        
        time.sleep(SLEEP_SECONDS)


def process_requests():
    if requests_queue.empty():
        print("Черга пуста, немає заявок для обробки.")
        return

    count = random.randint(MIN_REQUESTS, MAX_REQUESTS)
    for _ in range(count):
        if not requests_queue.empty():
            request = requests_queue.get()
            print(f"Обробляється: {request}")
        else:
            print("Черга спорожніла достроково.")
            break
        
        time.sleep(SLEEP_SECONDS)


def main():
    print("Система обробки заявок запущена. Натисніть Ctrl+C для виходу.\n")
    try:
        while True:
            generate_requests()
            process_requests()
    except KeyboardInterrupt:
        print("\nРоботу програми завершено.")


if __name__ == "__main__":
    main()
