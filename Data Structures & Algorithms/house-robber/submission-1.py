class Solution:
    def rob(self, nums: List[int]) -> int:
        rob1 = rob2 = 0
        # rob1 : res up to prev house
        # rob2 : res up to house before that

        for n in nums:
            temp = max(n + rob2, rob1)
            rob2 = rob1
            rob1 = temp

            # when we move to next house, rob1 will be best up to prev
            # house, rob2 will be best up to house before that
        return rob1

        # [1, 3, 2, 1]