class Solution:
    def inversionCount(self, arr):
        count =0
        def divideAndConqure(start,end):
            if start == end:
                return [arr[start]]
            mid = start+((end-start)>>1)
            left = divideAndConqure(start,mid)
            right = divideAndConqure(mid+1,end)

            # print(left,right)
            nonlocal count
            merged_array = []
            i=j=0
            m,n = len(left),len(right)
            while i<m or j<n:
                if i <m and j<n:
                    if right[j] < left[i]:
                        count+= m-i
                        # print(i,count)
                        # print(left,right,count)
                        merged_array.append(right[j])
                        j+=1
                    else:
                        merged_array.append(left[i])
                        i+=1
                    
                elif i<m:
                    merged_array.append(left[i])
                    i+=1
                else:
                    merged_array.append(right[j])
                    j+=1
            # print("merged",merged_array)
            return merged_array
        resp = divideAndConqure(0,len(arr)-1)
        return count
if __name__ == '__main__':
    solution = Solution()
    print(solution.inversionCount([2, 3, 7, 1, 3, 5]))

"""


"""