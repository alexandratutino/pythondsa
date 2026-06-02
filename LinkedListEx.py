class Node:
	def __init__(self, value) :
		self.value = value
		self.next = None

class LinkedList: 
	def __init__(self, value) :
		# create a node
		new_node = Node(value)
		self.head = new_node
		self.tail = new_node
		self.length = 1

	def append(self, value) :
		# create a node and add to end
		new_node = Node(value)
		if self.head == None :
			self.head = new_node
			self.tail = new_node
		else :
			self.tail.next = new_node
			self.tail = new_node
		self.length +=1
		return True
	

	def pop(self) :
		# test
		self.value = value

	def prepend(self, value) :
		# create a node and add to beginning
		self.value = value

	def insert(self, index, value) :
		# create a node and add to index
		self.value = value

	def remove (self, index) :
		# test
		self.value = value

	def printList(self) :
		temp = self.head
		while temp is not None :
			print(temp.value)
			temp = temp.next


# After creating constructor, create a LinkedList
my_linked_list = LinkedList(4)
print("constructor ", my_linked_list.head.value)
my_linked_list.append(5)
my_linked_list.printList()

