class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        #hash map

        hashMap = { num:indx for indx,num in enumerate(nums)}

        for old,new in operations:
            indx = hashMap[old]
            hashMap[old] = -1
            hashMap[new] = indx

        for num,indx in hashMap.items():
            if indx>=0:
                nums[indx] = num
        
        return nums