class Node :
	def __init__(self,value) :
		self.value = value
		self.next = None

class Stack :
	def __init__(self,value) :
		new_node = Node(value)
		self.top = new_node
		self.height = 1

	def push(self,value) :
		new_node = Node(value)
		if self.height == 0 :
			self.top = new_node
		else :
			new_node.next = self.top
			self.top = new_node
		self.height += 1

	def pop(self) :
		#

	def print_stack(self) :
		temp = self.top
		while temp is not None :
			print(temp.value)
			temp = temp.next

	def print_height(self) :
		print(self.height)

my_stack = Stack(4)
my_stack.push(2)
my_stack.push(3)
my_stack.push(9)

my_stack.print_stack()
my_stack.print_height()