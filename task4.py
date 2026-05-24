import heapq
import uuid

import matplotlib.pyplot as plt
import networkx as nx


class Node:
  def __init__(self, key, color="skyblue"):
    self.left = None
    self.right = None
    self.val = key
    self.color = color
    self.id = str(uuid.uuid4())


def build_heap_tree(values):
  heap_values = list(values)
  heapq.heapify(heap_values)

  if not heap_values:
    return None

  nodes = [Node(value) for value in heap_values]
  for index, node in enumerate(nodes):
    left_index = 2 * index + 1
    right_index = 2 * index + 2

    if left_index < len(nodes):
      node.left = nodes[left_index]
    if right_index < len(nodes):
      node.right = nodes[right_index]

  return nodes[0]


def add_edges(graph, node, pos, x=0, y=0, layer=1):
  if node is None:
    return graph

  graph.add_node(node.id, color=node.color, label=str(node.val))

  if node.left is not None:
    graph.add_edge(node.id, node.left.id)
    left_x = x - 1 / 2 ** layer
    pos[node.left.id] = (left_x, y - 1)
    add_edges(graph, node.left, pos, x=left_x, y=y - 1, layer=layer + 1)

  if node.right is not None:
    graph.add_edge(node.id, node.right.id)
    right_x = x + 1 / 2 ** layer
    pos[node.right.id] = (right_x, y - 1)
    add_edges(graph, node.right, pos, x=right_x, y=y - 1, layer=layer + 1)

  return graph


def draw_tree(tree_root):
  if tree_root is None:
    print("Heap is empty.")
    return

  tree = nx.DiGraph()
  pos = {tree_root.id: (0, 0)}
  add_edges(tree, tree_root, pos)

  colors = [data[1]["color"] for data in tree.nodes(data=True)]
  labels = {node_id: data["label"] for node_id, data in tree.nodes(data=True)}

  plt.figure(figsize=(9, 6))
  nx.draw(
    tree,
    pos=pos,
    labels=labels,
    arrows=False,
    node_size=2500,
    node_color=colors,
    font_size=10,
  )
  plt.title("Binary Heap as a Tree")
  plt.show()


def main():
  values = [10, 4, 15, 20, 0, 7, 9, 3, 8]
  heap_root = build_heap_tree(values)
  draw_tree(heap_root)


if __name__ == "__main__":
  main()