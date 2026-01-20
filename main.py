from abc import ABC, abstractmethod

# class Product(ABC):
#     def __init__(self, name, price, categories: list, in_stock):
#         self.__name = name
#         self.__price = price
#         self.categories = categories
#         self.in_stock = in_stock
#
#     @property
#     def name(self):
#         return self.__name
#
#     @name.setter
#     def name(self, value):
#         self.__name = value
#
#     @name.deleter
#     def name(self):
#         del self.__name
#
#     @property
#     def price(self):
#         return self.__price
#
#     @price.setter
#     def price(self, value):
#         self.__price = value
#
#     @price.deleter
#     def price(self):
#         del self.__price
#
#
# class ElectronicProduct(Product):
#     def __init__(self, name, price, categories, in_stock, waranty_year):
#         super().__init__(name, price, categories, in_stock)
#         self.__waranty_year = waranty_year
#
#     @property
#     def waranty_year(self):
#         return self.__waranty_year
#
#     @waranty_year.setter
#     def waranty_year(self, value):
#         self.__waranty_year = value
#
#     @waranty_year.deleter
#     def waranty_year(self):
#         del self.__waranty_year
#
# e_p1 = ElectronicProduct("Iphone", 1200, ["phone", "laptop"], "True", 2020)
# e_p2 = ElectronicProduct("Nokia", 200, ["phone"], "False", 2022)
# setattr(e_p1, "waranty_year", 2023)
# e_p2.categories.extend(["Keyboard", "mouse"])
# print(e_p1.name)
# print(e_p1.price)
# print(e_p1.__dict__)
# print(e_p2.__dict__)
# print(f"Telefon nomi: {getattr( e_p1, 'name')}")
# delattr(e_p1, 'name')
# if not hasattr(e_p1, 'name'):
#     print(f"Telefon nomi: Topilmadi")
# print(e_p2.price)


class Team(ABC):
    def __init__(self, team_name, coach, players: list, country):
        self.__team_name = team_name
        self.__coach = coach
        self.players = players
        self.country = country

    @property
    def team_name(self):
        return self.__team_name

    @team_name.setter
    def team_name(self, team_name):
        self.__team_name = team_name

    @team_name.deleter
    def team_name(self):
        del self.__team_name

    @property
    def coach(self):
        return self.__coach

    @coach.setter
    def coach(self, coach):
        self.__coach = coach

    @coach.deleter
    def coach(self):
        del self.__coach


class FootballTeam(Team):
    def __init__(self, team_name, coach, players: list, country, stadium):
        super().__init__(team_name, coach, players, country)
        self.__stadium = stadium

    @property
    def stadium(self):
        return self.__stadium

    @stadium.setter
    def stadium(self, stadium):
        self.__stadium = stadium

    @stadium.deleter
    def stadium(self):
        del self.__stadium

    @staticmethod
    def is_full_team(players):
        return len(players) >= 11


p = FootballTeam("Paxtakor", "K.Tadjiyev", ["Pavel Pavlyuchenko", "Vladimir Nazarov",
    "Nazarov Sanjar", "Dilshod Saitov", "Shahzod Azmiddinov",
    "Abdulla Abdullayev", "Mukhammadkodir Khamraliev", "Bekhruz Askarov",
    "Odiljon Khamrobekov", "Dragan Ceran", "Sardor Rashidov", "Przemyslaw Banaszak", "Pulatkhuja Kholdorkhonov"], "Uzbekistan", "Paxtakor_stadium" )

p.players.extend([ "Dostonbek Khamdamov", "Khozimat Erkinov", "Abbosbek Fayzullaev"])
print(getattr(p, "team_name"))
setattr(p, "stadium", "Bunyodkor")
print(p.__dict__)
del p.stadium
if not hasattr(p, "stadium"):
    print(f"Jamoaning stadioni yo'q")





















