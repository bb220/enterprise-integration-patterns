from queue import Empty, Queue


class MessageRouter:
    def __init__(self) -> None:
        self.inQueue: Queue[str] = Queue()
        self.outQueue1: Queue[str] = Queue()
        self.outQueue2: Queue[str] = Queue()

    def consume(self) -> None:
        while True:
            try:
                message = self.inQueue.get_nowait()
            except Empty:
                break

            self.onMessage(message)

    def onMessage(self, message: str) -> None:
        if self.isConditionFulfilled():
            self.outQueue1.put(message)
            return

        self.outQueue2.put(message)

    def isConditionFulfilled(self) -> bool:
        return True


def queue_contents(message_queue: Queue[str]) -> list[str]:
    return list(message_queue.queue)


def main() -> None:
    router = MessageRouter()
    sample_messages = [
        "message-1",
        "message-2",
        "message-3",
        "message-4",
    ]

    for message in sample_messages:
        router.inQueue.put(message)

    router.consume()

    print(f"inQueue empty: {router.inQueue.empty()}")
    print(f"outQueue1: {queue_contents(router.outQueue1)}")
    print(f"outQueue2: {queue_contents(router.outQueue2)}")


if __name__ == "__main__":
    main()
