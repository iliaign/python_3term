class Solution:
    

    def removeDuplicates(self, nums: list[int]) -> int:
        unic_el_idx = 1
        for i in range(1,len(nums)):
            if nums[i] != nums[i-1]:
               nums[unic_el_idx] = nums[i]
               unic_el_idx+=1
        return unic_el_idx
                
A = Solution()
b = [1,1,4,5, 5, 5, 6, 7]
A.removeDuplicates(b)
print(b)
