class student():
    def __init__(self,name,user_name,password,marks):
        self.name = name
        self.user_name = user_name
        self.password = password
        self.marks = marks
    def  showDetails(self):
        print(self.name)
        print(self.user_name)


s1 = student("James","Player","Ilovecoding",67)
s2 = student("Patrick","Swiper","Ilovenoodles",98)

print(s1.name)
s2.showDetails()

        