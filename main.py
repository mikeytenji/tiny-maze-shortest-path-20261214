import os
import re
import sys
from collections import Counter, defaultdict, deque
for rows in os.listdir('/input'):
    out = open('/output/' + rows[:-2] + 'out', 'w')
    for rows in open('/input/' + rows).read().split(' ')[1:]:
        rows = rows[rows.find('\n') + 1:] + '\n' * len(rows)
        start = rows.find('E')
        dist = [-1] * len(rows)
        dist[start] = 0
        queue = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in node - 1, node + 1, node - rows.find('\n') - 1, node + rows.find('\n') + 1:
                if rows[nxt] in '.S' and dist[nxt] == -1:
                    dist[nxt] = dist[node] + 1
                    queue.append(nxt)
        print(dist[rows.find('S')], file = out)
