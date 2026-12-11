class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        headset = set()
        for n in nums:
            if n in headset:
                return True
            headset.add(n)
        return False        

        