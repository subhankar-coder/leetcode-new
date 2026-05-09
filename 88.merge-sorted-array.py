from typing import List

class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        insert_index,i,j=m+n-1,m-1,n-1
        while i>=0 or j>=0:
            if i>=0 and j>=0:
                if nums1[i] >= nums2[j]:
                    nums1[insert_index]=nums1[i]
                    i-=1
                else:
                    nums1[insert_index] = nums2[j]
                    j-=1
            elif j>=0:
                nums1[insert_index]=nums2[j]
                j-=1
            elif i>=0:
                break

            insert_index-=1
        # print(i,j)`
        # nums1.reverse()
        print(nums1)


if __name__ == "__main__":
    soluion = Solution()
    soluion.merge([4,5,6,0,0,0],3,[1,2,3],3)

"""
we are approaching both the arrays form the end and trying to set the largest elements first (descending order)and by doing this we will eventually be only left with the sorted array in ascending order
bish e bish e bishokhoi
"""
