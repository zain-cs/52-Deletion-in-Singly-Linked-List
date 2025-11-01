#Implementation of a Singly Linked List with deletion operation in Python
# Node class — represents each element of the linked list
class Node:
    def __init__(self, data):
        self.data = data      # Store value
        self.next = None      # Pointer to next node


# Linked List class — manages all operations
class LinkedList:
    def __init__(self):
        self.head = None      # Initially list is empty

    # Insert new node at the end
    def insert(self, data):
        new_node = Node(data)
        if not self.head:     # Empty list → new node becomes head
            self.head = new_node
            return
        current = self.head
        while current.next:   # Traverse to last node
            current = current.next
        current.next = new_node

    # Delete a node by value
    def delete(self, key):
        current = self.head

        # Case 1: List is empty
        if not current:
            print("List is empty!")
            return

        # Case 2: Node to delete is the head
        if current.data == key:
            self.head = current.next
            current = None
            return

        # Case 3: Search for node to delete
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next

        # Case 4: If node not found
        if not current:
            print(f"{key} not found in the list.")
            return

        # Case 5: Unlink the node
        prev.next = current.next
        current = None

    # Display all nodes
    def display(self):
        if not self.head:
            print("List is empty.")
            return
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")


# Example usage
ll = LinkedList()
ll.insert(10)
ll.insert(20)
ll.insert(30)
ll.insert(40)

print("Original Linked List:")
ll.display()

print("\nDeleting 20...")
ll.delete(20)
ll.display()

print("\nDeleting 10 (head node)...")
ll.delete(10)
ll.display()

print("\nDeleting 50 (not in list)...")
ll.delete(50)
ll.display()
