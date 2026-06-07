class Vechile:
    def __init__(self,name,model):
        self.name=name
        self.model=model
    def get_name(self):
        return (self.name)
    def get_model(self):
        return (self.model)
    def set_name(self,value):
        self.name=value

v=Vechile("Ford","HX011")
print(v.get_name())
print(v.get_model())
v.set_name("Ferrari")
print(v.get_name())