"""
LeetCode 4: Median of Two Sorted Arrays - Binary Search Approach
Time: O(log(min(m,n))), Space: O(1)
"""

class Solution:
    def findMedianSortedArrays(self, nums1, nums2):
        # Line 1: Ensure nums1 is always the smaller array for optimization
        # This reduces search space from log(m+n) to log(min(m,n))
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
        
        # Line 2: Store lengths of both arrays
        m = len(nums1)  # Length of smaller array
        n = len(nums2)  # Length of larger array
        
        # Line 3: Initialize binary search boundaries for nums1
        left = 0    # Minimum elements we can take from nums1 (take 0 elements)
        right = m   # Maximum elements we can take from nums1 (take all m elements)
        
        # Line 4: Start binary search loop
        while left <= right:
            
            # Line 5: Calculate partition position in nums1 (how many elements to take)
            i = (left + right) // 2
            
            # Line 6: Calculate corresponding partition position in nums2
            # Total left partition must have (m+n+1)//2 elements
            # If we take i from nums1, we need j from nums2 where i+j = (m+n+1)//2
            j = (m + n + 1) // 2 - i
            
            # Line 7: Find maximum element in left partition of nums1
            # If i=0, we took no elements from nums1, so use -infinity
            # Otherwise, use the last element we took: nums1[i-1]
            max_left_1 = float('-inf') if i == 0 else nums1[i - 1]
            
            # Line 8: Find minimum element in right partition of nums1  
            # If i=m, we took all elements from nums1, so use +infinity
            # Otherwise, use the first element we didn't take: nums1[i]
            min_right_1 = float('inf') if i == m else nums1[i]
            
            # Line 9: Find maximum element in left partition of nums2
            # If j=0, we took no elements from nums2, so use -infinity
            # Otherwise, use the last element we took: nums2[j-1]
            max_left_2 = float('-inf') if j == 0 else nums2[j - 1]
            
            # Line 10: Find minimum element in right partition of nums2
            # If j=n, we took all elements from nums2, so use +infinity  
            # Otherwise, use the first element we didn't take: nums2[j]
            min_right_2 = float('inf') if j == n else nums2[j]
            
            # Line 11: Check if current partition is valid
            # Valid means: max(left_partition) <= min(right_partition)
            # We need both conditions: max_left_1 <= min_right_2 AND max_left_2 <= min_right_1
            if max_left_1 <= min_right_2 and max_left_2 <= min_right_1:
                
                # Line 12: Found valid partition! Now calculate median
                # Check if total number of elements is even or odd
                if (m + n) % 2 == 0:
                    # Line 13: Even total - median is average of two middle elements
                    # Middle elements are: max of left partition and min of right partition
                    left_max = max(max_left_1, max_left_2)      # Largest in left partition
                    right_min = min(min_right_1, min_right_2)   # Smallest in right partition
                    return (left_max + right_min) / 2.0         # Return their average
                else:
                    # Line 14: Odd total - median is the largest element in left partition
                    # (Left partition has one more element than right partition)
                    return float(max(max_left_1, max_left_2))
            
            # Line 15: Current partition is invalid, adjust search range
            elif max_left_1 > min_right_2:
                # Line 16: We took too many elements from nums1 (nums1's left max > nums2's right min)
                # Move partition left by reducing right boundary
                right = i - 1
            else:
                # Line 17: We took too few elements from nums1 (nums2's left max > nums1's right min)  
                # Move partition right by increasing left boundary
                left = i + 1


# Test the solution
def test():
    solution = Solution()
    
    # Test case 1: [1,3] + [2] = [1,2,3] -> median = 2
    print(f"Test 1: {solution.findMedianSortedArrays([1, 3], [2])}")  # Expected: 2.0
    
    # Test case 2: [1,2] + [3,4] = [1,2,3,4] -> median = (2+3)/2 = 2.5
    print(f"Test 2: {solution.findMedianSortedArrays([1, 2], [3, 4])}")  # Expected: 2.5

if __name__ == "__main__":
    test()