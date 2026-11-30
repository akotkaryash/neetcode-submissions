class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums2 = sorted(nums)
        n = len(nums2)
        result = []
        for i in range(0, n-2):
            if nums2[i] > 0:
                break

            if i > 0 and nums2[i] == nums2[i-1]:
                continue

            left = i+1
            right = n-1
            num1 = nums2[i]
            while left < right:
                if left < right and left > i+1 and nums2[left] == nums2[left-1]:
                    left += 1
                    continue
                if left < right and right < n-1 and nums2[right] == nums2[right+1]:
                    right -= 1
                    continue

                if left >= right:
                    break

                total = nums2[i] + nums2[left] + nums2[right]
                if total == 0:
                    result.append([nums2[i], nums2[left], nums2[right]])
                    left += 1
                    right -= 1
                elif total > 0:
                    right -= 1
                else:
                    left += 1
        return result
        

