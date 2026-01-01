from solutions import Solution

nums = [0,1,2,2,3,0,4,2]
val = 2
print(f"nums: {nums} - val: {val}")

k , expecteNums = Solution().removeElement(nums, val)
print(f"k: {k} - expectedNums: {expecteNums}")