# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def partition(self, head: ListNode | None, x: int) -> ListNode | None:
        lessThan, greaterThan = [], []

        while head:
            if head.val < x:
                lessThan.append(head)
            else:
                greaterThan.append(head)
            head = head.next

        tempNode = ListNode(-1)

        prevNode = tempNode
        for node in lessThan:
            prevNode.next = node
            node.next = None

            prevNode = node

        for node in greaterThan:
            prevNode.next = node
            node.next = None

            prevNode = node

        return tempNode.next