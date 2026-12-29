import collections

class ListNode:
    def __init__(self, val, prev=None, next=None):
        self.val = val
        self.prev = prev
        self.next = next


class LinkedList:
    def __init__(self):
        self.left = ListNode(0)
        self.right = ListNode(0, self.left)
        self.left.next = self.right
        self.map = {}

    def length(self):
        return len(self.map)

    def pushRight(self, val):
        node = ListNode(val, self.right.prev, self.right)

        self.map[val] = node
        self.right.prev.next = node
        self.right.prev = node

    def pop(self, val):
        if val not in self.map:
            return

        node = self.map[val]
        prev, nxt = node.prev, node.next

        prev.next = nxt
        nxt.prev = prev

        self.map.pop(val)

    def popLeft(self):
        if self.length() == 0:
            return None

        res = self.left.next.val
        self.pop(res)
        return res

    def update(self, val):
        self.pop(val)
        self.pushRight(val)


class LFUCache:

    def __init__(self, capacity: int):
        self.cap = capacity
        self.lfuCnt = 0

        self.valMap = {}
        self.countMap = collections.defaultdict(int)
        self.listMap = collections.defaultdict(LinkedList)

    def counter(self, key):
        cnt = self.countMap[key]

        self.countMap[key] += 1

        self.listMap[cnt].pop(key)
        self.listMap[cnt + 1].pushRight(key)

        if cnt == self.lfuCnt and self.listMap[cnt].length() == 0:
            self.lfuCnt += 1

    def get(self, key: int) -> int:
        if key not in self.valMap:
            return -1

        self.counter(key)
        return self.valMap[key]

    def put(self, key: int, value: int) -> None:
        if self.cap == 0:
            return

        if key in self.valMap:
            self.valMap[key] = value
            self.counter(key)
            return

        if len(self.valMap) == self.cap:
            res = self.listMap[self.lfuCnt].popLeft()

            self.valMap.pop(res)
            self.countMap.pop(res)

        self.valMap[key] = value
        self.countMap[key] = 1
        self.listMap[1].pushRight(key)

        self.lfuCnt = 1



# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)