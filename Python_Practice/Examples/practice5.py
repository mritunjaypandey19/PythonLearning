lst1 = [('a',10),('b',20),('c',30)]
myDict = {k.upper():v**2 for k,v in lst1}
print(myDict)


#range=range(1000,10000)

genRng = (x for x in range(1,10) if x%2==0)
print(next(genRng))
print(next(genRng))
print(next(genRng))
print(next(genRng))
