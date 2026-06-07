class Student:
    def __init__(self,name,age):
        self._name=name
        self.age=age
    @property
    def name(self):
        return self._name
    @name.setter
    def name(self,value):
        self._name=value
stud=Student("Sambad",22)
print(stud.name)
stud.name="Hancy"
print(stud.name)