package main

import(
	"fmt"
)

var helper func(int)
func permute(nums []int) [][]int {
	var list [][]int
	n := len(nums)
	helper = func(index int){
		if index >=n{
			copied := make([]int,n)
			copy(copied,nums)
			list = append(list,copied)
			return 
		}
		for i:= index; i<n;i++{
			nums[index],nums[i] = nums[i],nums[index]
			helper(index+1)
			nums[index],nums[i] = nums[i],nums[index]
		}
	}
	helper(0)
	return list
	
}

func main() {
	fmt.Println(permute([]int{1}))
}