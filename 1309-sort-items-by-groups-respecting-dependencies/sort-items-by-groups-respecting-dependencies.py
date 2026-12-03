from collections import defaultdict, deque

class Solution(object):
    def sortItems(self, n, m, group, beforeItems):
        """
        :type n: int
        :type m: int
        :type group: List[int]
        :type beforeItems: List[List[int]]
        :rtype: List[int]
        """
        # 1. Give each ungrouped item (-1) its own unique group ID
        group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = group_id
                group_id += 1
                
        # 2. Build graphs and in-degree arrays for items and groups
        item_graph = defaultdict(list)
        item_indegree = [0] * n
        
        group_graph = defaultdict(list)
        group_indegree = [0] * group_id
        
        for curr in range(n):
            for prev in beforeItems[curr]:
                item_graph[prev].append(curr)
                item_indegree[curr] += 1
                
                if group[prev] != group[curr]:
                    group_graph[group[prev]].append(group[curr])
                    group_indegree[group[curr]] += 1
                    
        # Helper for Kahn's Topological Sort
        def topo_sort(graph, indegree, total_nodes):
            queue = deque([i for i in range(total_nodes) if indegree[i] == 0])
            order = []
            while queue:
                node = queue.popleft()
                order.append(node)
                for nei in graph[node]:
                    indegree[nei] -= 1
                    if indegree[nei] == 0:
                        queue.append(nei)
            return order if len(order) == total_nodes else []
            
        # 3. Topologically sort both items and groups
        item_order = topo_sort(item_graph, item_indegree, n)
        group_order = topo_sort(group_graph, group_indegree, group_id)
        
        if not item_order or not group_order:
            return []
            
        # 4. Group sorted items together, then flatten by sorted group order
        ordered_items_in_group = defaultdict(list)
        for item in item_order:
            ordered_items_in_group[group[item]].append(item)
            
        res = []
        for grp in group_order:
            res.extend(ordered_items_in_group[grp])
            
        return res
