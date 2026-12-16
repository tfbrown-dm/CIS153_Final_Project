"""
Hashtable implementation to store and get recipes using recipe name as the keys. Chaining with linked lists to handle collisions.
"""


class RecipeChainingHashTableItem:
    def __init__(self, item_key, item_value):
        self.key = item_key
        self.value = item_value
        self.next = None


class RecipeHashTable:
    def __init__(self, initial_capacity=23):
        self.table = [None] * initial_capacity

    # Return non-negative hash value
    def hash(self, key):
        return abs(hash(key))

    # Searches for the item with the key
    # Returns item's value if found, None if not
    def get(self, key):

        bucket_index = self.hash(key) % len(self.table)

        # Search linked list for key
        item = self.table[bucket_index]
        while item is not None:
            if key == item.key:
                return item.value
            item = item.next

        return None

    def insert(self, key, value):
        bucket_index = self.hash(key) % len(self.table)

        # Search linked list. If key exisits in item, replace value. Otherwise insert.
        current_item = self.table[bucket_index]
        previous_item = None

        while current_item is not None:
            if key == current_item.key:
                current_item.value = value
                return True
            previous_item = current_item
            current_item = current_item.next

        # Insert into an empty bucket or append to existing chain
        if self.table[bucket_index] is None:
            self.table[bucket_index] = RecipeChainingHashTableItem(key, value)
        else:
            previous_item.next = RecipeChainingHashTableItem(key, value)
        return True

    def get_all_recipes(self):
        recipes = []

        for bucket in self.table:
            current_item = bucket

            while current_item is not None:
                recipes.append(current_item.value)
                current_item = current_item.next
        return recipes
