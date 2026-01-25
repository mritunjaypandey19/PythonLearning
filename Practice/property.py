class Student:
    def __init__(self,phy,chem,maths):
        self.phy = phy
        self.chem = chem
        self.maths = maths
    
    @property
    def percentage(self):
        total = self.phy + self.chem + self.maths
        return (total / 300) * 100
    

s1=Student(85, 90, 80)
print(f"Student Percentage: {s1.percentage}%")

s1.phy = 80
print(f"Updated Student Percentage: {s1.percentage}%")