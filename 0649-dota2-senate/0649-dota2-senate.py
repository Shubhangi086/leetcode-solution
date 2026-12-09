class Solution:
    def predictPartyVictory(self, senate: str) -> str:
        q1=deque()
        q2=deque()
        for i in range(len(senate)):
            if senate[i]=='R':
                q1.append(i)
            else:
                q2.append(i)
        while q1 and q2 :
            q1_idx=q1.popleft()
            q2_idx=q2.popleft()
            if q1_idx<q2_idx:
                q1.append(q1_idx+len(senate))
            else:
                q2.append(q2_idx+len(senate))
        return "Radiant" if q1 else "Dire"
