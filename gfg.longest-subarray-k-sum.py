class Solution:
    def longestSubarray(self, arr, k):  
        arr.insert(0,0)
        n,map,result = len(arr),{0:0},0
        for i in range(1,n):
            ele = arr[i-1]+arr[i]
            if (ele-k) in map:
                result = max(result,i-map[ele-k])
            if ele not in map:
                map[ele]=i
            arr[i]=ele
        return result
        
if __name__ == "__main__":
    solution = Solution()
    print(solution.longestSubarray([10, 5, 2, 7, 1, -10],15))
