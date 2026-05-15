class Course:
    center = "Najot Ta'lim"

    def __init__(self, title, duration):
        self.title = title
        self.duration = duration

    def show_info(self):
        print(f"Kurs: {self.title}")
        print(f"Davomiyligi: {self.duration} oy")


c1 = Course("Python", 6)
c2 = Course("Frontend", 8)

c1.show_info()
print("----------")
c2.show_info()
