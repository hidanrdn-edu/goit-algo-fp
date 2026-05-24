from heapq import heappop, heappush


def dijkstra(graph, start_vertex):
	distances = {vertex: float("inf") for vertex in graph}
	previous_vertices = {vertex: None for vertex in graph}
	distances[start_vertex] = 0

	priority_queue = [(0, start_vertex)]

	while priority_queue:
		current_distance, current_vertex = heappop(priority_queue)

		if current_distance > distances[current_vertex]:
			continue

		for neighbor, weight in graph[current_vertex].items():
			distance = current_distance + weight
			if distance < distances[neighbor]:
				distances[neighbor] = distance
				previous_vertices[neighbor] = current_vertex
				heappush(priority_queue, (distance, neighbor))

	return distances, previous_vertices


def build_path(previous_vertices, start_vertex, end_vertex):
	path = []
	current_vertex = end_vertex

	while current_vertex is not None:
		path.append(current_vertex)
		if current_vertex == start_vertex:
			break
		current_vertex = previous_vertices[current_vertex]

	if not path or path[-1] != start_vertex:
		return []

	return list(reversed(path))


def print_shortest_paths(graph, start_vertex):
	distances, previous_vertices = dijkstra(graph, start_vertex)

	print(f"Shortest paths from vertex {start_vertex}:")
	for vertex in graph:
		path = build_path(previous_vertices, start_vertex, vertex)
		path_text = " -> ".join(path) if path else "unreachable"
		distance_text = distances[vertex]
		print(f"{start_vertex} to {vertex}: {path_text}, distance = {distance_text}")


def main():
	graph = {
		"A": {"B": 4, "C": 2},
		"B": {"A": 4, "C": 1, "D": 5},
		"C": {"A": 2, "B": 1, "D": 8, "E": 10},
		"D": {"B": 5, "C": 8, "E": 2, "F": 6},
		"E": {"C": 10, "D": 2, "F": 2},
		"F": {"D": 6, "E": 2},
	}

	print_shortest_paths(graph, "A")


if __name__ == "__main__":
	main()
