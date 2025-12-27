from solutions import Solution
from linkedList import single

el_l1 = [2, 4, 3]
el_l2 = [5, 6, 4]

l1 = single.SingleLinkedList()
l2 = single.SingleLinkedList()

for i in el_l1:
    l1.append(i)
for i in el_l2:
    l2.append(i)

print("L1:", l1.display())
print("L2:", l2.display())

solution = Solution()
result = solution.addTwoNumbers_02(l1.head, l2.head)
print("Result:", result.display())





        
