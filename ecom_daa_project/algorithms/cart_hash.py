class Node:
    def __init__(self, key, value):
        self.key = key
        self.value = value
        self.next = None

class CartHashTable:
    def __init__(self, capacity=100):
        self.capacity = capacity
        self.size = 0
        self.table = [None] * self.capacity

    def _hash(self, key):
        return hash(key) % self.capacity

    def add_item(self, product_id, product_details):
        index = self._hash(product_id)
        if self.table[index] is None:
            self.table[index] = Node(product_id, product_details)
            self.size += 1
        else:
            current = self.table[index]
            while current:
                if current.key == product_id:
                    current.value['quantity'] = current.value.get('quantity', 1) + product_details.get('quantity', 1)
                    return
                if current.next is None:
                    break
                current = current.next
            current.next = Node(product_id, product_details)
            self.size += 1

    def remove_item(self, product_id):
        index = self._hash(product_id)
        current = self.table[index]
        prev = None
        while current:
            if current.key == product_id:
                if prev:
                    prev.next = current.next
                else:
                    self.table[index] = current.next
                self.size -= 1
                return True
            prev = current
            current = current.next
        return False

    def view_cart(self):
        items = []
        for i in range(self.capacity):
            current = self.table[i]
            while current:
                items.append((current.key, current.value))
                current = current.next
        return items