package main

import "fmt"


func minCut(s string) int {
	n := len(s)
	isPalindrome := make([][]bool,n)
	cuts := make([]int,n)
	for i:=0;i<n;i++{
		cuts[i] = i
	}
	for i:= range isPalindrome{
		isPalindrome[i]= make([]bool,n)
	}
	for i:=0;i<n;i++{
		isPalindrome[i][i] = true
	}
	for l:=2; l<=n;l++{
		for i:=0;i<=n-l;i++{
			if l==2 && s[i]==s[i+1]{
				isPalindrome[i][i+1]=true
			}else{
				isPalindrome[i][i+l-1] = (s[i]==s[i+l-1]) && (isPalindrome[i+1][i+l-2]) 
			}
		}
	}
	for i:= range cuts{
		if isPalindrome[0][i]{
			cuts[i]=0
		}else{
			maxInts:= int(^uint(0) >> 1)
			for j:=1;j<=i;j++{
				if isPalindrome[j][i]{
					maxInts = min(maxInts,cuts[j-1]+1)
				}
			}
			cuts[i] = maxInts
		}
	}
	//fmt.Println(isPalindrome,cuts)
	
	return cuts[n-1]
}

func minCutExpansion(s string)int{
	n := len(s)
	cuts := make([]int,n)
	for i:= range cuts{
		cuts[i]=i
	}
	expand:= func(l,r int){
		for l>=0 && r<n && s[l]==s[r]{
			if l==0{
				cuts[r]=0
			}else{
				cuts[r]=min(cuts[r],cuts[l-1]+1)
			}
			l--
			r++
		}
	}
	for i := range cuts{
		expand(i,i)
		expand(i,i+1)
	}
	return cuts[n-1]
}

func main(){
	fmt.Println(minCutExpansion("geek"))
}

/*
geek

0 1 2 3

g -> 0
ge -> 1
gee -> min(2,1)=1
geek -> 2	
	
*/
