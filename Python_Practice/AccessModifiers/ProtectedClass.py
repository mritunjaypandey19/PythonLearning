class ProtectedClass:
    def __init__(self):
        self._protected_attribute = "I am protected"

    def _protected_method(self):
        print(self._protected_attribute)

class SubClass(ProtectedClass):
    def access_protected(self):
        self._protected_method() # Accessible within subclass
        print(self._protected_attribute) # Accessible within subclass

obj = SubClass()
obj.access_protected()
# Accessing from outside the class is technically possible but discouraged by convention
print(obj._protected_attribute)