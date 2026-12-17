"""
File: listinterface.py

Interfaces for lists and list iterators
"""

class List_Interface(object):
    """Interface for all list types."""

    # Constructor
    def __init__(self, source_collection = None):
        """Sets the initial state of self, which includes the
        contents of source_collection, if it's present."""
        pass

    # Accessor methods
    def is_empty(self):
        """Returns True if len(self) == 0, or False otherwise."""
        return True

    def __len__(self):
        """-Returns the number of items in self."""
        return 0

    def __str__(self):
        """Returns the string representation of self."""
        return ""

    def __iter__(self):
        """Supports iteration over a view of self."""
        return None

    def __add__(self, other):
        """Returns a new instance of the type of self
        containing the contents of self and other."""
        return None

    def __eq__(self, other):
        """Returns True if self equals other,
        or False otherwise."""
        return False

    def __getitem__(self, i):
        """Precondition: 0 <= i < len(self)
        Returns the item at position i.
        Raises: Index_Error."""
        return None

    def index(self, item):
        """Precondition: item is in the list.
        Returns the position of item.
        Raises: Value_Error if the item is not in the list."""
        return 0

    # Mutator methods
    def clear(self):
        """Makes self become empty."""
        pass

    def add(self, item):
        """Inserts item at the end of the list."""
        pass

    def remove(self, item):
        """Precondition: item is in self.
        Raises: Value_Error if item in not in self.
        Postcondition: item is removed from self."""
        pass

    def insert(self, i, item):
        """Inserts the item at position i."""
        pass

    def pop(self, i = None):
        """Precondition: 0 <= i < len(self).
        Removes and returns the item at position i.
        If i is None, i is given a default of len(self) - 1.
        Raises: Index_Error."""
        return None

    def __setitem__(self, i, item):
        """Precondition: 0 <= i < len(self)
        Replaces the item at position i with item.
        Raises: Index_Error."""
        pass

