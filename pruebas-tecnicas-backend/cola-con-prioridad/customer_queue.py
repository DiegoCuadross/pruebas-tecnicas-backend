class CustomerQueue:

    def __init__(self):
        self.vip = []
        self.preferential = []
        self.regular = []

    def enqueue(self, name, priority):

        if priority == 1:
            self.vip.append(name)

        elif priority == 2:
            self.preferential.append(name)

        else:
            self.regular.append(name)

    def dequeue(self):

        if self.vip:
            return self.vip.pop(0)

        if self.preferential:
            return self.preferential.pop(0)

        if self.regular:
            return self.regular.pop(0)

        return None


if __name__ == "__main__":

    cq = CustomerQueue()

    cq.enqueue("Alice", 3)
    cq.enqueue("Bob", 2)
    cq.enqueue("Charlie", 1)
    cq.enqueue("Dave", 2)

    print(cq.dequeue())
    print(cq.dequeue())
    print(cq.dequeue())
    print(cq.dequeue())
    print(cq.dequeue())