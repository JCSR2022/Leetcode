class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        #hash map

        # hashMap = { num:indx for indx,num in enumerate(nums)}

        # for old,new in operations:
        #     indx = hashMap[old]
        #     del hashMap[old]
        #     hashMap[new] = indx

        # for num,indx in hashMap.items():
        #     nums[indx] = num
        
        # return nums

        #--------------

#inverso

        hash_map = {}

        for old, new in reversed(operations):
            hash_map[old] = hash_map.get(new, new)

        return [hash_map.get(num, num) for num in nums]