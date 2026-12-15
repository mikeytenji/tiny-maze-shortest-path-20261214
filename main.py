import os, sys
file = os.listdir('/input')[0]
sys.stdout = open('/output/' + file[:-2] + 'out', 'w')
for lines in open('/input/' + file).read().split(' ')[1:]:
  width = len(lines.split('\n')[1]) + 1
  lines += ' ' * width
  dist = {lines.find('E'): 0}
  queue = list(dist)
  for node in queue:
    for nxt in (node + 1, node - 1, node + width, node - width):
      if nxt not in dist and lines[nxt] in '.S':
        dist[nxt] = dist[node] + 1
        queue.append(nxt)
  print(dist.get(lines.find('S'), -1))
