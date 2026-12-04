class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        ans=[0]*len(temperatures)
        stack=[]
        for i in range(len(temperatures)):
            j=temperatures[i]
            while stack:
                prev_day=stack[-1]
                if j> temperatures[prev_day]:
                    stack.pop()
                    ans[prev_day]=i-prev_day
                else:
                    break
            stack.append(i)
        return ans
                    
                    
               
                
        