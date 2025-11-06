class Node:
    def __init__(self, data):  # constructor
        self.data = data
        self.next = None

class SinglyLinkedList:
    class EmptyListException(Exception):
        pass

    class NodeNotFoundException(Exception):
        pass

    def __init__(self):  # constructor
        self.__head = None
        self.__tail = None
        self.__count = 0

    def build_forward_list(self, iterable):
        for item in iterable:
            self.__append(item)

    def build_backward_list(self, iterable):
        for item in iterable:
            self.__prepend(item)

    def __append(self, value):
        new_node = Node(value)
        if self.__head is None:
            self.__head = self.__tail = new_node
        else:
            self.__tail.next = new_node
            self.__tail = new_node
        self.__count += 1

    def __prepend(self, value):
        new_node = Node(value)
        new_node.next = self.__head
        self.__head = new_node
        if self.__tail is None:
            self.__tail = new_node
        self.__count += 1

    def insert_after(self, after_value, new_value):
        if self.__head is None:
            raise self.EmptyListException()

        current = self.__head
        while current and current.data != after_value:
            current = current.next

        if current is None:
            raise self.NodeNotFoundException()

        new_node = Node(new_value)
        new_node.next = current.next
        current.next = new_node

        if current == self.__tail:  
            self.__tail = new_node  

        self.__count += 1

    def display(self):
        current = self.__head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(" -> ".join(elements))

    def display_reverse(self):
        def _reverse_recursive(node):
            if node is None:
                return []
            return _reverse_recursive(node.next) + [node.data]

        print(" <- ".join(map(str, _reverse_recursive(self.__head))))

    def __iter__(self):
        current = self.__head
        while current:
            yield current.data
            current = current.next

    def __len__(self):
        return self.__count             