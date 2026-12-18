# Road Networks Fastest

[![make.fun bounty](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/ansyahh/road-networks-fastest/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/ansyahh/road-networks-fastest/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Entry for the make.fun bounty "32 Road Networks: Fastest Python Shortest Paths".

`main.py` reads the maps from `/input/<id>.in`, runs one multi-source Dijkstra
per map (all hubs seeded at distance 0, heap entries packed into a single int),
and writes one line per map to `/output/<id>.out`: the count of reachable nodes
and the sum of their shortest distances from the nearest hub.
