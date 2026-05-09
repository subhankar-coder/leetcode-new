package main

import(
	"fmt"
	"strings"
)
var getPermutationHelper func(int)
var helper func()
func getPermutation(n int, k int) string {
    nums := make([]int,n)
    for i:= range nums{
    	nums[i]=i+1
    }
    var list [][]int
    getPermutationHelper= func(index int){
    	if index >= n{
    		// fmt.Println(nums)
    		copied := make([]int,n)
    		copy(copied,nums)
    		list = append(list,copied)
    		return
    	}
    	for i:=index;i<n;i++{
    		// fmt.Println(index,i)
    		nums[i],nums[index]=nums[index],nums[i]
    		getPermutationHelper(index+1)
    		nums[index],nums[i]=nums[i],nums[index]
    	}
    }
    getPermutationHelper(0)
    fmt.Println(list)
    return strings.Trim(strings.Join(strings.Fields(fmt.Sprint(list[k-1])),""),"[]")
}

func getPermutationLixography(n int, k int) string {
	var list [][]int
	visited := make([]bool,n+1)
	var current []int
//	fmt.Println(list,visited,current)
	helper = func(){
		if len(current)==n{
			copied := make([]int,n)
			copy(copied,current)
			list = append(list,copied)
			return
		}
		for i:=1;i<=n;i++{
			if !visited[i]{
				visited[i]=true
				current = append(current,i)
				helper()
				visited[i]=false
				current = current[:len(current)-1]
			}
		}
	}
	helper()
	return strings.Trim(strings.Join(strings.Fields(fmt.Sprint(list[k-1])),""),"[]")
}

func getPermutationOptimized(n int, k int) string{
	fact := make([]int,n+1)
	fact[0]=1
	for i:=1;i<=n;i++{
		fact[i]=fact[i-1]*i
	}
	
	nums := make([]int ,n)
	for i:= range nums{
		nums[i]=i+1
	}
//	fmt.Println(nums,fact)
	result:=""
	k--
	for i:=0;i<n;i++{
		ln := len(nums)-1
		index := k/fact[ln]
//		fmt.Println(nums[index])
		result += fmt.Sprintf("%d",nums[index])
		k = k % fact[ln]
		nums = append(nums[:index], nums[index+1:]...)
	}
//	fmt.Println(result)
	return result
}
func main(){
	fmt.Println(getPermutationOptimized(3,3))
}

/*
							       [1,2,3]
				[1,2,3]            [2,1,3]                [3,2,1]
		[1,2,3]	    [1,3,2]  [2,1,3]	  [2,3,1]   [3,2,1]    [3,1,2]

	i -> index - n
		 swap(i,index)
		 backtrack(i+1)
		 swap(index,i)
	[1,2,3]
	0 1
	[2,1,3]

*/