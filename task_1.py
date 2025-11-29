from queue import Queue
import time
import random


class Request:
    def __init__(self, number):
        self.number = number

    def __str__(self):
        return f"Request-{self.number}"

    def __repr__(self):
        return str(self)


class RequestManager:
    count = 0

    def __init__(self):
        self.requests = Queue()

    def generate_request(self):
        RequestManager.count += 1
        request = Request(RequestManager.count)
        self.requests.put(request)
        print(f"+ Generated request - {request.number}")

    def process_request(self):
        if not self.requests.empty():
            request = self.requests.get()
            print(f"- Processed request - {request.number}")
        else:
            print("# There are no requests to process")


def main():
    manager = RequestManager()

    while True:
        num_generate = random.randint(1, 5)
        for _ in range(num_generate):
            manager.generate_request()

        num_process = random.randint(1, 7)
        for _ in range(num_process):
            manager.process_request()

        time.sleep(1)
        user_input = input("Write 'stop' to exit or press enter to continue: ")
        if user_input == 'stop':
            print("Stopping...")
            break

    print("Execution concluded")


if __name__ == "__main__":
    main()
