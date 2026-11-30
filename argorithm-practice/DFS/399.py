
from collections import defaultdict
from typing import List


class Solution:
    def calcEquation(self, equations: List[List[str]], values: List[float], queries: List[List[str]]) -> List[float]:

        graph = defaultdict(dict)
        for (u,v),k  in zip(equations, values):
            graph[u][v] = k
            graph[v][u] = 1/k

        def DFS(u, t, p, S):
            if u == t:
                return p
            S.add(u)
            for (v,w) in graph[u].items():
                if v not in S:
                    r = DFS(v,t,w * p, S)
                    if r != -1:
                        return r
            return -1


        Output = []

        for (s,t) in queries:
            if s not in graph or t not in graph:
                Output.append(-1)
            else:
                Output.append(DFS(s,t,1,set()))

        return Output


print(Solution().calcEquation(equations=[["a", "b"], ["b", "c"]], values=[2.0, 3.0],
                              queries=[["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]]))
