import re

pattern = r'^(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)(\.(25[0-5]|2[0-4]\d|1\d\d|[1-9]?\d)){3}$'

test = "255.168.1.1"


print(bool(re.match(pattern, test)))  # True