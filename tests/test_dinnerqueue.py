import unittest
from dinnerqueue import DinnerQueue


class TestDinnerQueue(unittest.TestCase):

    def setUp(self):
        self.dinner_queue = DinnerQueue()

    def test_empty_queue(self):
        self.assertTrue(self.dinner_queue.is_empty())
        self.assertIsNone(self.dinner_queue.peek())
        self.assertIsNone(self.dinner_queue.dequeue())

    def test_enqueue_and_peek(self):
        self.dinner_queue.enqueue("Spaghetti")

        self.assertFalse(self.dinner_queue.is_empty())
        self.assertEqual(self.dinner_queue.peek(), "Spaghetti")
        self.assertFalse(self.dinner_queue.is_empty())

    def test_fifo_order(self):
        self.dinner_queue.enqueue("Spaghetti")
        self.dinner_queue.enqueue("Tacos")
        self.dinner_queue.enqueue("Grilled Cheese")

        self.assertEqual(self.dinner_queue.dequeue(), "Spaghetti")
        self.assertEqual(self.dinner_queue.peek(), "Tacos")
        self.assertEqual(self.dinner_queue.dequeue(), "Tacos")
        self.assertEqual(self.dinner_queue.dequeue(), "Grilled Cheese")

        self.assertTrue(self.dinner_queue.is_empty())


if __name__ == "__main__":
    unittest.main()
