class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        mpp = {}
        for num in nums:
            mpp[num] = mpp.get(num, 0) + 1
        
        # Create bucket
        bucket = [[] for _ in range(len(nums)+1)]
        for num, freq in mpp.items():
            bucket[freq].append(num)
        
        ans = []

        # Traverse bucket in reverse
        for i in range(len(bucket) -1, 0, -1):
            for num in bucket[i]:
                ans.append(num)

                if len(ans) == k:
                    return ans
        