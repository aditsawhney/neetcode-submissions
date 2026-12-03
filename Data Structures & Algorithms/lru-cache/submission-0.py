class Node:
    def __init__(self, key, value):
        self.val, self.key = value, key
        self.prev, self.next = None, None

class LRUCache:
    def __init__(self, capacity):
        # use a doubly linked list, and a hash map
        self.cache = {}
        self.cap = capacity

        # LRU -> left is least, right is most recent
        self.left, self.right = Node(0,0), Node(0,0)
        self.left.next, self.right.prev = self.right, self.left
    
    def remove(self, node):
        # remove the node
        prev, nxt = node.prev, node.next
        prev.next = nxt
        nxt.prev = prev

    def insert(self, node):
        # insert a node at the right most position
        prev, nxt = self.right.prev, self.right
        prev.next = node
        nxt.prev = node
        node.next = nxt
        node.prev = prev
    
    def get(self, key) -> int:
        if key in self.cache:
            # remove the key from left, and insert it at right
            self.remove(self.cache[key])
            self.insert(self.cache[key])
            # return the value at key
            return self.cache[key].val
        return -1
    
    def put(self, key, value) -> None:
        # if key exists in the cache, remove it, then check the capacity
        # if capacity exceeds, remove from left, till capacity is acceptable
        # then, add to cache, and list
        if key in self.cache:
            self.remove(self.cache[key])
        self.cache[key] = Node(key, value)
        self.insert(self.cache[key])

        if len(self.cache) > self.cap:
            lru = self.left.next
            self.remove(lru)
            del self.cache[lru.key]
