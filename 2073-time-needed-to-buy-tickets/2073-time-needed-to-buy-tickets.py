class Solution:
    def timeRequiredToBuy(self, tickets: list[int], k: int) -> int:
        queue=deque()
        ans=0
        for i in range(len(tickets)):
            queue.append(i)
        while queue:
            idx= queue.popleft()
            tickets[idx]-=1
            ans+=1

            if tickets[idx]==0 and idx==k:
                return ans
            if tickets[idx]>0:
                queue.append(idx)
        return ans
