"""
File: linkedlist.py
"""

from node import Node
from listinterface import List_Interface

class Linked_List(List_Interface):
    """A link-based list implementation."""

    def add(self, item):
        """Inserts item at the end of the list."""

        new_node = Node(item)

        # If empty, adjust head and tail
        if self.is_empty():
            self.head = self.tail = new_node
        # Otherwise add after current tail
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    # Helper method returns node at position i.
    # No docstring comment because this isn't intended
    # to be used by the outside world.
    def get_node(self, i):
        """Helper method: returns a pointer to the node at position i."""

        if i < 0 or i >= (self.size):
            return None

        if i == 0:
            return self.head

        elif i == len(self) - 1:
            return self.tail

        curr_node = self.head.next
        counter = 1

        while counter < i:
            curr_node = curr_node.next
            counter += 1

        return curr_node

    def insert(self, i, item):
        """Inserts the item at position i."""

        if i < 0:
            i = 0
        elif i > len(self):
            i = len(self)

        if self.is_empty():
            self.add(item)
        else:
            new_node = Node(item)

            # Handle first node insert
            if i == 0:
                new_node.next = self.head
                self.head = new_node
                self.size += 1
            # Handle any other location
            elif i != len(self):
                prev_node = self.get_node(i - 1)
                new_node.next = prev_node.next
                prev_node.next = new_node
                self.size += 1
            # Use add() every time the new node will be last
            else:
                self.add(item)
        

    def pop(self, i = None):
        """Precondition: 0 <= i < len(self).
        Removes and returns the item at position i.
        If i is None, i is given a default of len(self) - 1.
        Raises: Index_Error."""

        if i is None:
            i = len(self) - 1

        if i < 0 or i >= len(self):
            raise IndexError("List index out of range")

        # Handle removing index 0
        if i == 0:
            removed_node = self.head.data
            self.head = self.head.next

            # Update tail as necessary
            if len(self) == 1:
                self.tail = self.head
        else:
            prev_node = self.get_node(i - 1)
            removed_node = prev_node.next.data

            # Update tail as necessary
            if prev_node.next is self.tail:
                self.tail = prev_node

            prev_node.next = prev_node.next.next

        self.size -= 1

        return removed_node
        

    def __getitem__(self, i):
        """Precondition: 0 <= i < len(self)
        Returns the item at position i.
        Raises: Index_Error."""

        if i < 0 or i >= len(self):
            raise IndexError("List index out of range")
        
        return self.get_node(i).data

    def __setitem__(self, i, item):
        """Precondition: 0 <= i < len(self)
        Replaces the item at position i.
        Raises: Index_Error."""

        if i < 0 or i >= len(self):
            raise IndexError("List index out of range")
        
        self.get_node(i).data = item

    def replace(self, index, item):
        """Preconditions: 0 <= i < len(self)
        Replaces the items at the given position with item.
        Raises: Index_Error.
        """

        self[index] = item

    def index(self, item):
        """Precondition: item is in the list.
        Returns the position of item.
        Raises: Value_Error if the item is not in the list."""

        for i in range(len(self)):
            if self[i] == item:
                return i

        raise ValueError(f"{item} was not found in the list.")
        

    def remove(self, item):
        """Precondition: item is in self.
        Raises: Value_Error if item in not in self.
        Postcondition: item is removed from self."""

        index = self.index(item)

        self.pop(index)

    ####################################
    ### FUNCTIONS BELOW ARE COMPLETE ###
    ####################################

    def __init__(self, source_collection = None):
        """Sets the initial state of self, which includes the
        contents of source_collection, if it's present."""

        self.head = self.tail = None
        self.size = 0

        if source_collection is not None:
            for i in source_collection:
                self.add(i)

    def __iter__(self):
        """Supports iteration over a view of self."""

        cursor = self.head
        while cursor is not None:
            yield cursor.data
            cursor = cursor.next

    def __str__(self):
        """Returns the string representation of self."""

        list_string = ""

        count = 1
        for i in self:
            list_string += str(count) + ". " + str(i) + "\n"
            count += 1

        return list_string

    def clear(self):
        """Makes self become empty."""

        self.head = self.tail = None
        self.size = 0

    def is_empty(self):
            """Returns True if len(self) == 0, or False otherwise."""

            return self.size == 0

    def __len__(self):
        """Returns the number of items in self."""

        return self.size
    
    def __eq__(self, other_list):
        """Returns whether or not two lists are equal"""

        if self is other_list:
            return True
        
        if type(self) != type(other_list):
            return False
        
        if len(self) != len(other_list):
            return False
        
        for i in range(len(self)):
            if self[i] != other_list[i]:
                return False
        return True

