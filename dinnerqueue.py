class DinnerQueue:
    def __init__(self):
        self.items = []

    def enqueue(self, recipe):
        self.items.append(recipe)

    def dequeue(self):

        # If queue is empty, return None. Otherwise return and remove first recipe
        if self.is_empty():
            return None
        return self.items.pop(0)

    def peek(self):
        # If queue is empty, return None. Otherwise return first recipe
        if self.is_empty():
            return None
        return self.items[0]

    def is_empty(self):
        return len(self.items) == 0
