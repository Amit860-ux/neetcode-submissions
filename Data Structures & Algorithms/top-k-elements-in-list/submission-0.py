class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mpp = {}
        for num in nums:
            mpp[num] = mpp.get(num, 0) + 1  

        sorted_list = sorted(mpp, key=mpp.get, reverse=True)

        return sorted_list[:k]


   
