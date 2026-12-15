
import os
import sys
e, = os.scandir('/input')
sys.stdout = open(f'/output/{e.name[: -2]}out', 'w')
for line in open(e.path).read().split(' ')[1:]:
  d = len(line.split()[1]) + 1
  line += ' ' * d
  dist = {line.index('E'): 0}
  queue = list(dist)
  for node in queue:
    for nxt in (node + 1, node - 1, node + d, node - d):
      if nxt not in dist and line[nxt] in '.SE':
        dist[nxt] = dist[node] + 1
        queue.append(nxt)
  print(dist.get(line.index('S'), -1))
