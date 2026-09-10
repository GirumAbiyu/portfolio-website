# This program conatins classes that model shape objects and a class for
# a specific exception
# @author Girum Abiyu

# Class Illegal_Shape_Error is an exception for invalid or unknown shapes
# @author Girum Abiyu
class Illegal_Shape_Error(Exception):
    def __init__(self, message = ""):
        super().__init__(message)
        

# Class Shape represents a shape with color
# @author Girum Abiyu
class Shape:
    def __init__(self, color = "black"):
        self.set_color(color)
        return self
        
    def set_color(self, color):
        self._color = color
        return self
    
    def get_color(self):
        return self._color
    
    def get_area(self):
        raise NotImplementedError()
    
    def __str__(self):
        return f"{type(self).__name__:s},{self._color}"
    
# Class Rectangle represents a rectangle with a length and witdth
# @author Girum Abiyu    
class Rectangle(Shape):
    def __init__(self, color = "black", length = 1, width  = 1):
        super().__init__(color).set_length(length).set_width(width)
        
    def set_length(self, length):
        if length <= 0:
            raise IllegalShapeError(f"Invalid rectangle length: {length:d}")
        self._length = length
        return self
    
    def get_length(self):
        return self._length
        
    def set_width(self, width):
        if width <= 0:
            raise IllegalShapeError(f"Invalid rectangle width: {width:d}")
        self._width = width
        return width
    
    def get_width(self):
        return self._width
    
    def get_area(self):
        return self.get_length() * self.get_width()
    
    def __str__(self):
        return f"{super().__str__()},{self.get_length():.1f},"+\
               f"{self.get_width():.1f}"
        
        
        
        
        
    


