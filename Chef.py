#creating a class named chef and inheriting its propeties in another specialized class named chinese_chef
class chef:
    def make_chicken(self):
        print("The chef is preparing chicken dish")
    def make_slad(self):
        print("The chef is preparing salad dish")
    def make_special_dish(self):
        print("The chef is preparing a special dish")

class chinese_chef(chef):
    def make_special_dish(self):
        print("The chef is preparing a special chinese dish")
    def make_fried_rice(self):
        print("The chef is preparing fried rice dish")

chinese_chef.make_slad(chinese_chef)
chinese_chef.make_special_dish(chef)
chinese_chef.make_special_dish(chinese_chef)