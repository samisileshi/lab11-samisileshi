# Lab 11 - Intermediate programming: async and sockets

import asyncio
import socket


async def gather_doubled(numbers):
    # Outline:
    #   - Problem: double every number, running all the work at the same time.
    #   - Example: [1, 2, 3, 4] -> [2, 4, 6, 8]
    #   - Steps:
    #       1. Write a small async helper that returns n * 2.
    #       2. Make one helper coroutine per number.
    #       3. Run them all together with asyncio.gather (keeps the order).
    #       4. Return the results as a list.
    async def double(n):
        return n * 2

    results = await asyncio.gather(*(double(n) for n in numbers))
    return list(results)


async def fastest(jobs):
    # Outline:
    #   - Problem: start every (label, delay) job at once and report which finishes first.
    #   - Example: [("A", 0.06), ("B", 0.02), ("C", 0.04)] -> "B"
    #   - Steps:
    #       1. Write an async helper that sleeps for `delay`, then returns `label`.
    #       2. Start one task per job so they all run concurrently.
    #       3. Loop over asyncio.as_completed - the first result out is the winner.
    #       4. Cancel the leftover tasks and return the winner's label.
    async def run_job(label, delay):
        await asyncio.sleep(delay)
        return label

    tasks = [asyncio.create_task(run_job(label, delay)) for label, delay in jobs]
    for finished in asyncio.as_completed(tasks):
        winner = await finished
        for task in tasks:
            task.cancel()
        return winner


def echo_once(host, port, message):
    # Outline:
    #   - Problem: send a message to a TCP server and return its reply as text.
    #   - Example: echo_once("127.0.0.1", 50011, "hello") -> "hello" (echo server)
    #   - Steps:
    #       1. Create a TCP socket and connect to (host, port).
    #       2. Encode the message to bytes and send it with sendall.
    #       3. Receive up to 1024 bytes of reply.
    #       4. Decode the bytes and return the string.
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.connect((host, port))
        s.sendall(message.encode())
        data = s.recv(1024)
    return data.decode()


def main():
    print(asyncio.run(gather_doubled([1, 2, 3, 4])))
    print(asyncio.run(fastest([("A", 0.06), ("B", 0.02), ("C", 0.04)])))


if __name__ == '__main__':
    main()
