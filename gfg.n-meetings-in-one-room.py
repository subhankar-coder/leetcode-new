

class Solution:
    def maximumMeetings(self,start,end):
        times = [[i,j] for i,j in zip(start,end)]
        times.sort(key= lambda x: (x[1],x[0]))
        n,count=len(start),1
        print(times)
        end=times[0][1]
        for i in range(1,n):
            if times[i][0] > end:
                count+=1
                end = times[i][1]
        return count
       

if __name__ == "__main__":
    start,end = [1, 3, 0, 5, 8, 5],[2, 4, 6, 7, 9, 9]
    solution = Solution()
    print(solution.maximumMeetings(start,end))
