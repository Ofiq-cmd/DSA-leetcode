class Solution:
    def maxProbability(self, n: int, edges: List[List[int]], successProb: List[float], start_node: int, end_node: int) -> float:
        graph = defaultdict(list)

        for (u, v), prob in zip(edges, successProb):
            graph[u].append((v, prob))
            graph[v].append((u, prob))

        max_prob = [0.0] * n
        max_prob[start_node] = 1.0

        heap = [(-1.0, start_node)]

        while heap:
            prob, node = heapq.heappop(heap)
            prob = -prob

            if node == end_node:
                return prob

            if prob < max_prob[node]:
                continue

            for nei, edge_prob in graph[node]:
                new_prob = prob * edge_prob

                if new_prob > max_prob[nei]:
                    max_prob[nei] = new_prob
                    heapq.heappush(heap, (-new_prob, nei))

        return 0.0