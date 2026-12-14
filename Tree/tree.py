from collections import deque

def solution(n, wires):
    graph = [[] for _ in range(n + 1)]

    for a, b in wires:
        graph[a].append(b)
        graph[b].append(a)

    answer = n

    for a, b in wires:
        # a-b 전선을 끊었다고 가정하고 a에서 탐색
        visited = [False] * (n + 1)
        visited[a] = True
        queue = deque([a])
        count = 0

        while queue:
            node = queue.popleft()
            count += 1

            for next_node in graph[node]:
                # 끊은 전선은 양방향 모두 지나가지 않음
                if (node == a and next_node == b) or \
                   (node == b and next_node == a):
                    continue

                if not visited[next_node]:
                    visited[next_node] = True
                    queue.append(next_node)

        difference = abs(count - (n - count))
        answer = min(answer, difference)

    return answer