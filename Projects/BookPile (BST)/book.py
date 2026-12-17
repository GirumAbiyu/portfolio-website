# A very simple book class.

class Book:
    
    def __init__(self, title = "", left = None, right = None):
        
        self.title = title
        self.left_child_ref = left
        self.right_child_ref = right