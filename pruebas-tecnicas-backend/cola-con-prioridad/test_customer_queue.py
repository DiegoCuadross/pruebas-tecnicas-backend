import unittest
from customer_queue import CustomerQueue


class TestCustomerQueue(unittest.TestCase):

    def test_priority(self):

        cq = CustomerQueue()

        cq.enqueue("Alice", 3)
        cq.enqueue("Bob", 2)
        cq.enqueue("Charlie", 1)

        self.assertEqual(cq.dequeue(), "Charlie")
        self.assertEqual(cq.dequeue(), "Bob")
        self.assertEqual(cq.dequeue(), "Alice")

    def test_empty(self):

        cq = CustomerQueue()

        self.assertIsNone(cq.dequeue())


if __name__ == "__main__":
    unittest.main()