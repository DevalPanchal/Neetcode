class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

# 1 → 2 → 3 → 4 → None
def reverseList(head: ListNode):
    curr = head
    prev = None

    while curr:
        next = curr.next
        curr.next = prev
        prev = curr 
        curr = next

    return prev

def buildList(values):
    # Builds a linked list from a Python list, e.g. [1, 2, 3] -> 1 → 2 → 3 → None
    dummy = ListNode()
    tail = dummy
    for v in values:
        tail.next = ListNode(v)
        tail = tail.next
    return dummy.next


def toList(head, limit=1000):
    # Turns a linked list back into a Python list so it's easy to compare.
    # Stops after `limit` nodes in case a bug made the list loop forever.
    out = []
    while head and len(out) < limit:
        out.append(head.val)
        head = head.next
    if head:
        out.append("...CYCLE?")
    return out


# ---------- test cases: (input, expected reversed list) ----------

tests = [
    ([1, 2, 3, 4], [4, 3, 2, 1]),       # the example in the comment above
    ([1, 2, 3, 4, 5], [5, 4, 3, 2, 1]), # odd length
    ([0, 1, 2, 3], [3, 2, 1, 0]),       # LeetCode example 1 (NeetCode version)
    ([1, 2], [2, 1]),                   # two nodes
    ([7], [7]),                         # single node stays the same
    ([], []),                           # empty list: head is None
    ([5, 5, 5], [5, 5, 5]),             # duplicate values
    ([-1, 0, 1], [1, 0, -1]),           # negative values
]

for values, expected in tests:
    try:
        got = toList(reverseList(buildList(values)))
    except Exception as e:
        got = f"ERROR: {type(e).__name__}: {e}"
    status = "PASS" if got == expected else "FAIL"
    print(f"{status}  input={values}  got={got}  expected={expected}")
