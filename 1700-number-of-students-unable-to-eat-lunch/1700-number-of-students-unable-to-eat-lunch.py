class Solution:
    def countStudents(self, students: list[int], sandwiches: list[int]) -> int:
        count=[0,0]
        for i in students:
            count[i]+=1
        ans=len(sandwiches)
        for j in sandwiches:
            if count[j]==0:
                break
            if ans==0:
                break
            count[j]-=1
            ans-=1
        return ans