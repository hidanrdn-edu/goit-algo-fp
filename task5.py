from collections import deque
import uuid

import matplotlib.pyplot as plt
from matplotlib.colors import to_hex
import networkx as nx


class Node:
	def __init__(self, key, color="skyblue"):
		self.left = None
		self.right = None
		self.val = key
		self.color = color
		self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0, y=0, layer=1, color_map=None, order_map=None):
	if node is None:
		return graph

	graph.add_node(
		node.id,
		color=color_map.get(node.id, node.color) if color_map else node.color,
		label=f"{node.val}\n{order_map[node.id]}" if order_map and node.id in order_map else str(node.val),
	)

	if node.left is not None:
		graph.add_edge(node.id, node.left.id)
		left_x = x - 1 / 2 ** layer
		pos[node.left.id] = (left_x, y - 1)
		add_edges(
			graph,
			node.left,
			pos,
			x=left_x,
			y=y - 1,
			layer=layer + 1,
			color_map=color_map,
			order_map=order_map,
		)

	if node.right is not None:
		graph.add_edge(node.id, node.right.id)
		right_x = x + 1 / 2 ** layer
		pos[node.right.id] = (right_x, y - 1)
		add_edges(
			graph,
			node.right,
			pos,
			x=right_x,
			y=y - 1,
			layer=layer + 1,
			color_map=color_map,
			order_map=order_map,
		)

	return graph


def build_color_map(order):
	if not order:
		return {}, {}

	palette = plt.cm.Blues_r
	denominator = max(len(order) - 1, 1)
	color_map = {}
	order_map = {}

	for index, node in enumerate(order):
		color_map[node.id] = to_hex(palette(index / denominator))
		order_map[node.id] = index + 1

	return color_map, order_map


def dfs_traversal(root):
	if root is None:
		return []

	stack = [root]
	visited = set()
	order = []

	while stack:
		node = stack.pop()
		if node is None or node.id in visited:
			continue

		visited.add(node.id)
		order.append(node)

		if node.right is not None:
			stack.append(node.right)
		if node.left is not None:
			stack.append(node.left)

	return order


def bfs_traversal(root):
	if root is None:
		return []

	queue = deque([root])
	visited = {root.id}
	order = []

	while queue:
		node = queue.popleft()
		order.append(node)

		if node.left is not None and node.left.id not in visited:
			visited.add(node.left.id)
			queue.append(node.left)

		if node.right is not None and node.right.id not in visited:
			visited.add(node.right.id)
			queue.append(node.right)

	return order


def draw_tree(tree_root, traversal_order, title):
	if tree_root is None:
		print("Tree is empty.")
		return

	color_map, order_map = build_color_map(traversal_order)
	tree = nx.DiGraph()
	pos = {tree_root.id: (0, 0)}
	add_edges(tree, tree_root, pos, color_map=color_map, order_map=order_map)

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
	plt.title(title)
	plt.show()


def build_demo_tree():
	root = Node(0)
	root.left = Node(4)
	root.left.left = Node(5)
	root.left.right = Node(10)
	root.right = Node(1)
	root.right.left = Node(3)
	return root


def main():
	root = build_demo_tree()

	dfs_order = dfs_traversal(root)
	draw_tree(root, dfs_order, "Depth-first traversal")

	bfs_order = bfs_traversal(root)
	draw_tree(root, bfs_order, "Breadth-first traversal")


if __name__ == "__main__":
	main()
