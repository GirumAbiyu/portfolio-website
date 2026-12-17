from book import Book
from linkedlist import Linked_List

class Book_Pile():
  """
  Book_Pile stores a list of books organized by length of title,
with the book having the longest title at the top of the pile.

  Member Variables:
      root (None or Book): Stores None or the Node of the book that is at the
    middle of the book pile.

      size (int): Stores the number of books in the book pile.
  """

  def __init__(self, books = []):
    """
    Initializes the book pile with a given collection of books or None.

    Member Variable:
      books (object): A collection of books to initialize the book pile with.
    """
    self.root = None
    self.size = 0

    for title in books:
      self.add_book(title)

  def clear(self):
    """Clears all books from the book pile."""
    self.root = None

  def is_empty(self):
    """
    Checks if the book pile is currently empty.

    Returns:
      bool: Indicates whether the pile is empty.
    """
    return self.size == 0

  def __len__(self):
    """Returns the number of books currently in the book pile."""
    return self.size

  def contains(self, title):
    """
    Checks if a book with the given title exists in the pile.

    Parameters:
      title (str): Title of book to check for in pile.

    Returns:
      bool: Indicates whether a book with the given 
    title exists in the pile.
    """
    try:
      return type(self.inorder(self.root, Linked_List(), True).index(title)) is int
    except ValueError:
      return False

  def __eq__(self, other_pile):
    """
    Compares two book piles for equal contents.
    
    Parameter:
      other_pile (Book_Pile): The other book pile that is 
    being compared with self.

    Returns:
      bool: Indicates whether the two piles are equal
    """
    if self is other_pile:
      return True
    
    if type(self) != type(other_pile):
      return False
    
    if len(self) != len(other_pile):
      return False
    
    if self.inorder(self.root, Linked_List(), True) != \
      other_pile.inorder(other_pile.root, Linked_List(), True):
      return False
    
    return True

  def __str__(self):
    """
    Returns a string representation of the book pile.
    
    Returns:
      str: A string representation of the book pile as a list
    """
    books = self.inorder(self.root, Linked_List(), True)
    # self.__sort_by_length(books)

    books_str = ""
    for i in range(len(books) - 1):
      books_str += f"{i + 1}. {books[i]} ({len(books[i])})\n"
    
    return books_str + f"{len(books)}. {books[len(books) - 1]} ({len(books[len(books) - 1])})" \
      if len(books) > 0 else ""

  def __iter__(self):
    """
    Yields one book at a time from the pile, beginning with
  the book at the top.

    Returns:
      object: An interable object for a linked list that contains 
    the titles of the books in the book pile
    """
    return iter(self.inorder(self.root, Linked_List(), True))

  def book_position(self, title):
    """
    Returns the position of a book in the pile given its title.

    Parameter:
      title (str): The title of the book whose position should be returned.

    Returns:
      int: Position of the book in pile or -1 if book is not in pile
    """
    if not self.is_empty():
      book_titles = self.inorder(self.root, Linked_List(), True)
      for i in range(len(book_titles)):
        if book_titles[i] == title:
          return i + 1
    return (- 1)

  def __getitem__(self, position):
    """
    Returns the title of the book at the given position in the pile.

    Parameter:
      position (int): Position of the book whose title should 
    be returned.

    Raises:
      IndexError: Error for when an invalid position is provided

    Returns:
      str: The title of the book at the given position in the pile
    """
    if position < 1 or position > self.size:
      raise IndexError("ERROR: Invalid Position.")
    return self.inorder(self.root, Linked_List(), True)[position - 1]
  
  def rename(self, old_title, new_title):
    """
    Renames an existing book in the pile to a name not already in the pile.

    Parameters:
      old_title (str): The name of the book to rename.
      new_title (str): The new name to set for the specified book.

    Returns:
      bool: Indicates whether the specified node was successfully renamed.
    """
    if self.contains(old_title) and not self.contains(new_title):
      self.remove_book(old_title)
      self.add_book(new_title)
      return True
    return False

  def remove_position(self, position, message = True):
    """
    Removes a book from the pile at the given position.

    Parameters:
      position (int): The position of the book to remove in the pile.
      message (bool): Displays an error message based on where 
    the function is being called from.

    Returns:
      bool: Indicates whether the node at the specified position 
    was successfully removed.
    """
    try:
      if self.is_empty():
        raise IndexError("Pile is empty.")
      self.root = self.__find_and_remove(self.root, self.__getitem__(position))
      self.size -= 1
      return True
    except IndexError as err:
      if message:
        print(err)
      return False

  def remove_book(self, title):
    """
    Removes a book by finding its position within the pile.

    Parameter:
      title (str): The title of the book to remove from the pile.

    Returns:
      bool: Indicates whether the specified book
    was successfully removed.
    """
    if self.is_empty():
      return False
    return self.remove_position(self.book_position(title), False) is not False
  
  def __find_and_remove(self, subtree_root, node_to_remove_title):
    """
    A recursive helper function that removes a node from the 
  tree based on its title.

    Parameters:
      subtree_root (Book_Pile): The subtree being searched for the 
    book node with title node_to_remove_title.

      node_to_remove_title (str): Title of book node to remove from pile.

    Returns:
      Book: The root node of the book pile.
    """
    if subtree_root.title == node_to_remove_title:
      return self.__remove_node(subtree_root)
    
    if len(node_to_remove_title) >= len(subtree_root.title):
      subtree_root.right_child_ref =\
        self.__find_and_remove(subtree_root.right_child_ref, \
                               node_to_remove_title)
    else:
      subtree_root.left_child_ref =\
        self.__find_and_remove(subtree_root.left_child_ref, \
                               node_to_remove_title)
    
    return subtree_root
  
  def __remove_node(self, subtree_root):
    """
    Returns the value to replace subtree_root with in the book pile.
    
    Parameter:
      subtree_root (Book_Pile): The node to remove as the root of 
    a subtree from the book pile.

    Returns:
      Book or None: Reference that replaces the node being removed
    in the book pile.
    """
    # 1st Scenario - the node to remove is a leaf
    if subtree_root.left_child_ref is None and \
      subtree_root.right_child_ref is None:
      return None
    
    # 2nd Scenario - the node to remove has exactly one child (left or right)
    if subtree_root.left_child_ref is None and subtree_root.right_child_ref:
      return subtree_root.right_child_ref
    elif subtree_root.right_child_ref is None and subtree_root.left_child_ref:
      return subtree_root.left_child_ref
    
    # 3rd Scenario - node has two children (use inorder predecessor ref)
    iop_ref = subtree_root.left_child_ref

    while iop_ref.right_child_ref is not None:
      iop_ref = iop_ref.right_child_ref
    
    backed_up_iop_title = iop_ref.title
    self.remove_book(iop_ref.title)

    # To counteract decrementing the size of the tree twice
    # when the iop node is removed in the call to remove_book
    self.size += 1

    subtree_root.title = backed_up_iop_title

    return subtree_root

  def add_book(self, title):
    """
    Adds a book to the book pile using its title.
    
    Parameter:
      title (str): The title of the book to add to the pile.
    
    Returns:
      bool: Indicates whether the book with the specified title was
    successfully added to the book pile.
    """
    if self.is_empty():
      self.root = Book(title)
      self.size += 1
      return True
    else:
      return self.__add_helper(self.root, title)

  def __add_helper(self, subtree_root_ref, title):
    """
    A helper function that recursively locates the correct location in the pile
  for the book being added and places the book in that location.
    
    Parameter:
      subtree_root_ref (Book_Pile): Root node of subtree being 
    searched for proper location.

      title (str): Title of book to add to pile.

    Returns:
      bool: Indicates whether the new book was succefully added to the book pile.
    """
    if subtree_root_ref.title == title:
      return False
    if len(title) < len(subtree_root_ref.title):
      if subtree_root_ref.left_child_ref is None:
        subtree_root_ref.left_child_ref = Book(title)
        self.size += 1
        return True
      else:
        return self.__add_helper(subtree_root_ref.left_child_ref, title)
    else:
      if subtree_root_ref.right_child_ref is None:
        subtree_root_ref.right_child_ref = Book(title)
        self.size += 1
        return True
      else:
        return self.__add_helper(subtree_root_ref.right_child_ref, title)
  
  def inorder(self, root, node_list, titles = False):
      """
      Returns a linked list of book titles or nodes organized from 
    alphabetically greatest to least title, obtained by 
    traversing the book pile using inorder traversal.

      Parameters:
        root (Book_Pile): The root of the current subtree (initially root of pile)
        node_list (Linked_List): A linked list of book nodes or titles.
        titles (bool): Indicates whether the method should 
      return a linked list of book nodes or titles.

      Returns:
        Linked_List: A linked list object containing book nodes or book titles
      """
      if root is not None:
        self.inorder(root.left_child_ref, node_list, titles)

        # Return a linked list of titles or book nodes based on call
        node_list.insert(0, root.title if titles else root) 

        self.inorder(root.right_child_ref, node_list, titles)
      
      return node_list