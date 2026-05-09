package main

import(
	"fmt"
)
func mColor(v int, paths [][]int, m int) []int {
	graph := make([][]int,m)
	for i:=0;i<m;i++{
		graph[i]=[]int{}
	}
	fmt.Println(graph)
	return []int{}
}

func main() {
	v,edges,m := 4, [][]int{{0, 1}, {0, 2}, {0,3}, {1, 3}, {2, 3}},3
	fmt.Println(mColor(v,edges,m))
}