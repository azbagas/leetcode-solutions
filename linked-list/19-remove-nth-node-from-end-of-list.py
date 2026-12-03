from typing import List

# Definition for singly-linked list.
class ListNode:
    def __init__(self, x):
        self.val = x
        self.next = None


class LinkedList:
    def __init__(self):
        self.head = None

    def insertLast(self, val):
        if self.head == None:
            new_node = ListNode(val)
            self.head = new_node
        else:
            temp = self.head
            while temp.next != None:
                temp = temp.next
            temp.next = ListNode(val)

    def getList(self) -> list:
        values = []
        temp = self.head
        while temp != None:
            values.append(temp.val)
            temp = temp.next

        return values

    def getTail(self) -> ListNode:
        temp = self.head
        while temp.next != None:
            temp = temp.next

        return temp

"""
# Second way
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        stack = []
        temp = head

        while temp != None:
            stack.append(temp)
            temp = temp.next
        
        i = 1
        new_head = None
        while len(stack) != 0:
            node = stack.pop()
            
            if i == n:
                i += 1
                continue
            
            if new_head == None:
                new_head = node
                new_head.next = None
            else:
                node.next = new_head
                new_head = node
                
            i += 1
        
        return new_head
"""

# Neetcode optimal way
class Solution:
    def removeNthFromEnd(self, head: ListNode | None, n: int) -> ListNode | None:
        dummy = ListNode(0)
        dummy.next = head

        left = dummy
        right = head

        for i in range(n):
            right = right.next

        while right != None:
            right = right.next
            left = left.next
        
        left.next = left.next.next

        return dummy.next
        
if __name__ == "__main__":
    solution = Solution()
    
    # Create linked list
    data = [1, 2, 3, 4, 5]
    linked_list = LinkedList()
    for val in data:
        linked_list.insertLast(val)
    
    linked_list.head = solution.removeNthFromEnd(linked_list.head, 2)
    print(linked_list.getList())