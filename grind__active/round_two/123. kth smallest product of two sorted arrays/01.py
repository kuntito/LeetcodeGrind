class Solution:
    def kthSmallestProduct(
        self,
        nums1: list[int],
        nums2: list[int],
        k: int
    ) -> int:
        nums1.reverse()
        nums2.reverse()
        
        count = 0
        while nums1 and nums2:
            prevSecondNum = None
            if nums1[-1] < nums2[-1]:
                firstNum = nums1[-1]
                for secondNum in self.popFirstExploreSecond(nums1, nums2):
                    if prevSecondNum != secondNum:
                        count += 1
                        prevSecondNum = secondNum
                        print(f'{firstNum} * {secondNum} =',firstNum * secondNum)
                        
                    if count == k:
                        pd = firstNum * secondNum
                        return pd
            else:
                firstNum = nums2[-1]
                for secondNum in self.popFirstExploreSecond(nums2, nums1):
                    if prevSecondNum != secondNum:
                        count += 1
                        prevSecondNum = secondNum
                        print(f'{firstNum} * {secondNum} =',firstNum * secondNum)
                    if count == k:
                        pd = firstNum * secondNum
                        return pd
                                
                
    def popFirstExploreSecond(self, first, second):
        smallest = first.pop()
        
        for pd in self.getSmallestProduct(smallest, second):
            yield pd
            
    def getSmallestProduct(self, num, arr):        
        if num < 0:
            for target in arr:
                yield target
        if num >= 0:
            for idx in range(len(arr)-1, -1, -1):
                target = arr[idx]
                yield target


arr = [
    [
        [2,5],
        [3,4],
        2
    ],
    [
        [-4,-2,0,3],
        [2,4],
        6,
    ],
    [
        [-2,-1,0,1,2],
        [-3,-1,2,4,5],
        3,
    ]
]
foo, bar, baz = arr[-1]
sol = Solution()

res = sol.kthSmallestProduct(foo, bar, baz)
print('res is', res)