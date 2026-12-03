# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:    
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        if lists == None or len(lists) == 0:
            return None
    
        while len(lists) > 1:
            mergedList = []
            for i in range(0, len(lists), 2):
                l1 = lists[i]
                if (i+1) < len(lists):
                    l2 = lists[i+1]
                else:
                    l2 = None
                mergedList.append(self.mergeLists(l1, l2))
            
            lists = mergedList
        
        return lists[0]


    def mergeLists(self, l1, l2):
        curr1, curr2 = l1, l2
        ans = ListNode(-1)
        curr3 = ans

        while curr1 != None and curr2 != None:
            if curr1.val < curr2.val:
                curr3.next = curr1
                curr1 = curr1.next
            else:
                curr3.next = curr2
                curr2 = curr2.next
            curr3 = curr3.next
        
        if curr1 != None:
            curr3.next = curr1
        if curr2 != None:
            curr3.next = curr2
        
        return ans.next
        

        