
class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        from collections import defaultdict, deque

        # Assign a unique group to ungrouped items
        for i in range(n):
            if group[i] == -1:
                group[i] = m
                m += 1

        # Create graphs
        groupGraph = defaultdict(set)
        itemGraph = defaultdict(set)

        groupIndegree = [0] * m
        itemIndegree = [0] * n

        # Build dependency graphs
        for i in range(n):
            for prev in beforeItems[i]:
                if group[prev] == group[i]:
                    if i not in itemGraph[prev]:
                        itemGraph[prev].add(i)
                        itemIndegree[i] += 1
                else:
                    if group[i] not in groupGraph[group[prev]]:
                        groupGraph[group[prev]].add(group[i])
                        groupIndegree[group[i]] += 1

        # Topological sort function
        def topoSort(graph, indegree, total):
            queue = deque()

            for i in range(total):
                if indegree[i] == 0:
                    queue.append(i)

            result = []

            while queue:
                node = queue.popleft()
                result.append(node)

                for neighbor in graph[node]:
                    indegree[neighbor] -= 1

                    if indegree[neighbor] == 0:
                        queue.append(neighbor)

            if len(result) == total:
                return result

            return []

        # Sort groups
        sortedGroups = topoSort(groupGraph, groupIndegree, m)

        if not sortedGroups:
            return []

        # Sort items
        sortedItems = topoSort(itemGraph, itemIndegree, n)

        if not sortedItems:
            return []

        # Organize items by group
        groupItems = defaultdict(list)

        for item in sortedItems:
            groupItems[group[item]].append(item)

        # Build final answer
        answer = []

        for g in sortedGroups:
            answer.extend(groupItems[g])

        return answer
