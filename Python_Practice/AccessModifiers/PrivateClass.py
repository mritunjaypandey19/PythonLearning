class PrivateClass:
	def __init__(self):
		self.__private_attribute = "I am private"

	def get_private(self):
		return self.__private_attribute

obj = PrivateClass()
print(obj.get_private()) # Accessible through a public method
# print(obj.__private_attribute) # This will raise an AttributeError
# Accessing via name mangling is possible but generally avoided
print(obj._PrivateClass__private_attribute)