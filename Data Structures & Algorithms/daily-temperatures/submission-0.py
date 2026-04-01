class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = list()
        sol = list()
        for i in range(len(temperatures)-1,-1,-1):
            if not s:
                sol.append(0)
            elif temperatures[s[-1]]>temperatures[i]:
                sol.append(s[-1]-i)
            else:
                while s and temperatures[s[-1]]<=temperatures[i]:
                    s.pop()
                if not s:
                    sol.append(0)
                else:
                    sol.append(s[-1]-i)
            s.append(i)
        sol.reverse()
        return sol