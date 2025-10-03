# # pas = input("пароль " )
# # a = set(pas)
# # if len(a) == len(pas):
# #     print("все норм")
# # else:
# #     print("нет")
#
# # cit = ["Москва", "Питер", "Пермь", "Орел" ]
# # a = set(cit)
# # if len(a) == len(cit):
# #     print("Список")
# #     print(cit)
# # else:
# #     print("er")
# # tar = "Пермь"
# # if tar in cit:
# #      print('Пермь есть')
# # else:
# #     print("Пермь нету")
# # match = { "Иванов",  "Сидоров", "Динлов" }
# # rus = { "Иванов",  "Сидоров" }
# # info = { "Иванов",  "Динлов" }
# # m = set(match)
# # r = set(rus)
# # i = set(info)
# # print(r | i | m)
# #полщ
def calculate_circle_area(radius):
      area = 3.14 * radius * radius
      return area

def get_calculate_rectangle_area( width, length):
    area = width * length
    return area

def get_circle_len(radius):
     circle_len = 2 * 3.14 * radius
     return circle_len

def calculate (o, g, j):
    ru = o + g + j
    return ru


print("1. Рассчить площадь круга ")
print("2. Рассчить площадь прямогольника ")
print("3. Рассчить длину круга ")
print("4. Рассчить три числа ")
menu = input("Введите пункт меню: ")
if menu == "1":
    r1 = int(input("Введите радиус курга:  "))
    g1 = (calculate_circle_area(r1))
    print(g1)
if menu == "2":
    a = int(input("Введите длину:  "))
    b = int(input("Введите шрину:  "))
    g2 = (get_calculate_rectangle_area(a, b))
    print(g2)
if menu == "3":
    r3 = int(input("Введите длину круга:  "))
    g3 = (get_circle_len(r3))
    print(g3)
if menu == "4":
    a1 = int(input("Введите первое число:  "))
    b1 = int(input("Введите второе числа:  "))
    c1 = int(input("Введите третие числа:  "))
    g4 = (calculate(a1, b1, c1))
    print(g4)
#import random
#N = 10
#list_booble = []
#for i in range(N):
#    list_booble.append(random.randint(-10, 10))
#print( f"нач списка:{list_booble}")

#for i in range(N):
#    for j in range(N - 1 - i):
 #       if list_booble[j] > list_booble[j+1]:
#            list_booble[j], list_booble[j + 1] = list_booble[j+1], list_booble[j]
#print( f"фин список: {list_booble}")





