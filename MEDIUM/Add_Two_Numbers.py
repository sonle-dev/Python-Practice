from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy_head = ListNode(0)
        curr = dummy_head
        carry = 0
        
        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0
            val2 = l2.val if l2 else 0
        
            total = val1 + val2 + carry
            carry = total // 10
            
            curr.next = ListNode(total % 10)
            curr = curr.next
            
            if l1: l1 = l1.next
            if l2: l2 = l2.next
                
        return dummy_head.next


def array_to_linked_list(arr):
    """Chuyển đổi một mảng Python [2, 4, 3] thành Danh sách liên kết"""
    if not arr:
        return None
    head = ListNode(arr[0])
    curr = head
    for val in arr[1:]:
        curr.next = ListNode(val)
        curr = curr.next
    return head

def print_linked_list(head):
    """In Danh sách liên kết ra màn hình dưới dạng dễ nhìn (Ví dụ: 7 -> 0 -> 8)"""
    elements = []
    curr = head
    while curr:
        elements.append(str(curr.val))
        curr = curr.next
    print(" -> ".join(elements))

if __name__ == "__main__":
    
    list1 = array_to_linked_list([2, 4, 3])
    list2 = array_to_linked_list([5, 6, 4])
    
    print("Danh sách 1: ", end="")
    print_linked_list(list1)
    
    print("Danh sách 2: ", end="")
    print_linked_list(list2)
    
    # Khởi tạo class Solution và gọi hàm giải bài
    sol = Solution()
    result = sol.addTwoNumbers(list1, list2)
    
   
    print("Kết quả cộng: ", end="")
    print_linked_list(result) 