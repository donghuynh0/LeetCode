from linkedList import single

class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    # 01
    def twoSum_01(self, nums, target):
        map = dict()
        for i, v in enumerate(nums):
            # find all nums ( O(n) )
            cur = v
            r = target - cur
            # check r in map ( O(1) )
            if r in map:
                return [map[r], i]
            else:
                map[cur] = i
        return -1

    # 02
    def addTwoNumbers_02(self, l1, l2):
        rs = single.SingleLinkedList()
        carry = 0
        while l1 or l2 or carry:
            v1 = l1.data if l1 else 0
            v2 = l2.data if l2 else 0
            total = v1 + v2 + carry
            carry = total // 10
            digit = total % 10
            rs.append(data=digit)
            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return rs

    # 03
    def lengthOfLongestSubstring_03(s):
        if not s:
            return 0
        
        # use 2 points
        char_map = {}
        left = 0
        max_length = 0

        for right in range(len(s)):
            # check in existing chars and index char in existing char >= left point (in current window)
            if s[right] in char_map and char_map[s[right]] >= left :
                left = char_map[s[right]] + 1 

            # update right 
            char_map[s[right]] = right

            # compare len left-right and cur max 
            max_length = max(right - left + 1, max_length)
        
        return max_length  

    # 04                 
    def findMedianSortedArrays(self, nums1: int, nums2: int) -> int:
        # reduces from log(m+n) to log(min(m,n))
        if len(nums1) > len(nums2): 
            nums1, nums2 = nums2, nums1
        
        m = len(nums1)  
        n = len(nums2)  
        
        left = 0   
        right = m   
        
        while left <= right:
            # partition position in nums1 
            i = (left + right) // 2
            
            # partition position in nums2
            #  i+j = (m+n+1)//2
            j = (m + n + 1) // 2 - i
            
            # max in left , if i = 0 : -inf else at i - 1 ( last )
            max_left_1 = float('-inf') if i == 0 else nums1[i - 1]
            
            # min in left , if i = m : inf else at i ( first )
            min_right_1 = float('inf') if i == m else nums1[i]
            
            # max in right , if j = 0 : -inf else at j - 1 ( last )
            max_left_2 = float('-inf') if j == 0 else nums2[j - 1]
            
            # max in right , if j = 0 : inf else at j ( last )
            min_right_2 = float('inf') if j == n else nums2[j]
            
            # check if current partition is valid
            if max_left_1 <= min_right_2 and max_left_2 <= min_right_1:
                
                # even
                if (m + n) % 2 == 0:
                    
                    left_max = max(max_left_1, max_left_2)     
                    right_min = min(min_right_1, min_right_2)   
                    return (left_max + right_min) / 2.0
                # odd      
                else: 
                    return float(max(max_left_1, max_left_2))
            
            #  adjust search range
            elif max_left_1 > min_right_2:
                right = i - 1
            else:
                left = i + 1
    
    # 09
    def isPalindrome(self, x: int) -> bool: 
        if x < 0 or (x % 10 == 0 and x != 0):
            return False
        
        reversed_half = 0
        while x > reversed_half:
            reversed_half = reversed_half * 10 + x % 10
            x = x // 10

        # handle both even and odd x 
        return x == reversed_half or x == reversed_half // 10

    # 13
    def romanToInt(self, s: str) -> int:
        def reverse(s):
            return s[::-1]

        roman = {
            'I': 1,
            'V': 5,
            'X': 10,
            'L': 50,
            'C': 100,
            'D': 500,
            'M': 1000
        }

        # logic:
        # + cur < prev: substract
        # + cur > prev: add

        total = 0
        prev = 0  # right's val 

        for ch in reversed(s):
            val = roman[ch]
            if val < prev:
                total -= val
            else:
                total += val

            prev = val

        return total

    # 14
    # vertical scan
    def longestCommonPrefix_V(self, strs: [str]) -> str:
        # logic: 
        # consider first el as standard and compare remaining els

        if strs == None or len(strs) == 0:
            return ''
       
        f_str = strs[0]
        for i in range(len(f_str)):
            for j in range(1, len(strs)):
                if i == len(strs[j]) or f_str[i] != strs[j][i]:
                    return f_str[0:i]
        return f_str

    # 20
    def isValidParenthese(self, s: int ) -> bool:
        stack = []
        match = {')': '(', '}': '{', ']': '['}
        for ch in s:
            # close brackes
            if ch in match:
                if not stack or stack[-1] != match[ch]:
                    return False
                stack.pop()
            # open brackes
            else:
                stack.append(ch)
        return not stack

    # 21
    def mergeTwoLists(self, list1: ListNode, list2: ListNode):

        # use 2 points
        # value's point larger then move to right 

        dummy = ListNode(0)
        cur = dummy
        while l1 and l2:
            if l1.val <= l2.val:
                cur.next = l1
                l2 = l2.next
            else:
                cur.next = l2
                l1 = l1.next

            # update 
            cur = cur.next

        cur.next = l1 if l1 else l2 
        
        return dummy.next
    
    # 26
    def removeDuplicate(self, nums) -> int:
        if not nums:
            return 0

        # use 2 points
        # 1 for read
        # 1 for write 

        w_idx = 1
        for r_idx in range(1, len(nums)):
            if nums[r_idx] != nums[r_idx -1]:
                nums[w_idx] = nums[r_idx]
                w_idx += 1

        return w_idx, nums
    # 27
    def removeElement(self, nums, val) -> int:
        w_idx = 0
        for r_idx in range(len(nums)):
            if nums[r_idx] != val:
                nums[w_idx] = nums[r_idx]
                w_idx += 1

        return w_idx, nums

    # 28
    def strStr(self, haystack, needle) -> int:
        for i in range(len(haystack) - len(needle) + 1):
            if haystack[i:i+len(needle)] == needle:
                return i
        return -1
    
    # 35
    def searchInsert(self, nums, target) -> int:        
        left = 0
        right = len(nums) -1
        while left <= right:
            m = (right + left) // 2
            if nums[m] == target:
                return m
            elif nums[m] < target:
                left = m + 1
            else:
                right = m - 1

        if right > left:
            return right + 1
        return left 
    
    # 58
    def lengthOfLastWord(self, s) -> int:
        s = s.rstrip()
        length = 0
        for ch in s[::-1]:
            if ch == ' ':
                return length
            length += 1
        return len(s)

    # 66
    def plusOne(self, digits):
        carry = 1
        for i in range(len(digits)-1, -1, -1):
            total = digits[i] + carry
            digits[i] = total % 10
            carry = total // 10

            if not carry:
                break
        if carry:
            return [carry] + digits
    
    # 67
    def addBinary(self, a: str, b: str) -> str:
        result = ''
        carry = 0
        i, j = - 1, - 1
        
        while i >= -len(a) or j >= -len(b) or carry:
            digit_a = int(a[i]) if i >= -len(a) else 0
            digit_b = int(b[j]) if j >= -len(b) else 0

            print(f"i: {i} \t j: {j}\trs: {result}")
            total = digit_a + digit_b + carry
            result = str(total % 2) + result
            carry = total // 2 
            
            i -= 1
            j -= 1
        
        return result
    