class Node:
	def __init__(self, value, next_node=None):
		self.value = value
		self.next = next_node


class LinkedList:
	def __init__(self, iterable=None):
		self.head = None
		if iterable is not None:
			for value in iterable:
				self.append(value)

	def append(self, value):
		new_node = Node(value)
		if self.head is None:
			self.head = new_node
			return

		current = self.head
		while current.next is not None:
			current = current.next
		current.next = new_node

	def to_list(self):
		values = []
		current = self.head
		while current is not None:
			values.append(current.value)
			current = current.next
		return values

	@classmethod
	def from_head(cls, head):
		linked_list = cls()
		linked_list.head = head
		return linked_list


def reverse_list(head):
	previous = None
	current = head

	while current is not None:
		next_node = current.next
		current.next = previous
		previous = current
		current = next_node

	return previous


def insertion_sort_list(head):
	dummy = Node(0)
	current = head

	while current is not None:
		next_node = current.next
		position = dummy

		while position.next is not None and position.next.value < current.value:
			position = position.next

		current.next = position.next
		position.next = current
		current = next_node

	return dummy.next


def merge_sorted_lists(first_head, second_head):
	dummy = Node(0)
	tail = dummy

	left = first_head
	right = second_head

	while left is not None and right is not None:
		if left.value <= right.value:
			tail.next = left
			left = left.next
		else:
			tail.next = right
			right = right.next
		tail = tail.next

	tail.next = left if left is not None else right
	return dummy.next


def print_list(title, head):
	values = []
	current = head
	while current is not None:
		values.append(str(current.value))
		current = current.next
	print(f"{title}: {' -> '.join(values) if values else 'empty'}")


def demo():
	original = LinkedList([7, 3, 1, 9, 2])
	print_list("Original", original.head)

	reversed_head = reverse_list(original.head)
	print_list("Reversed", reversed_head)

	unsorted_list = LinkedList([5, 1, 8, 4, 2])
	sorted_head = insertion_sort_list(unsorted_list.head)
	print_list("Sorted", sorted_head)

	first = LinkedList([1, 4, 7])
	second = LinkedList([2, 3, 6, 8])
	merged_head = merge_sorted_lists(first.head, second.head)
	print_list("Merged", merged_head)


if __name__ == "__main__":
	demo()
