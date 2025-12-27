from linkedList import single

class Solution:
    #  == sort by problem id ==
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

        
