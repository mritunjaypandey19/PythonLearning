import sys
class PublicClass:
    def __init__(self):
        self.public_attribute = "I am public"
    def public_method(self):
        return self.public_attribute
    
obj = PublicClass()
print(obj.public_method())
print(obj.public_attribute)    
print(sys.modules[__name__].__name__)
print(__name__)