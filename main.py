r= float(input("радиус"))
pi=3.14159
s=pi * r ** 2
print("площадь:",s)

a=float(input("введите а(не равен 0)"))
b=float(input("введите b"))
if a!=0:
    x=-b/a
    print("корень",x)
else:
    print("a  не равно 0")
c=float(input("градусы по Цельсию"))
f=9/5 * c +32
print("Фаренгейт",f)

a=float(input("введите число"))
b=float(input("введите число"))
c=float(input("введите число"))
avg=(a+b+c)/3
print("среднее",avg)
one=5 + 2 * 3 - 4 // 2
two=(3+5) * (2+4)//2
th=-3 + 6 // 2 * 4
ff=5 + 4 * 5 ** 2 + 7
print(f"Результаты: \n1) {one}\n2) {two}\n3) {th}\n4) {ff}")



 password = input("Введите пароль: ")
 confirm_password = input("Подтвердите пароль: ")
 if password == confirm_password:
     print("Пароль принят")
 else:
     print("Пароль не принят")


seat = int(input("Введите номер места 1-54: "))
if 1<=seat<=54:
    if 1<=seat<=36:
        if seat % 2==0:
            print('купе верхнее')
        else:
            print('купе нижнее')
    if 36<seat<=54:
        if seat % 2==0:
            print('боковое верхнее место')
        else:
            print('боковое нижнее место')
else:
    print('нет места')


 year = int(input('введите год'))
 if  ((year%4==0 and year %100 !=0) or (year %400 ==0)):
     print(year , 'високосный')
 else:
     print(year , 'не високосный')


color1 = input("Введите первый цвет (красный, синий, желтый)").lower()
color2 = input("Введите первый цвет (красный, синий, желтый)").lower()
primaty_colors = ["красный, синий, желтый"]

if color1 not in primaty_colors or color2 not in primaty_colors:
    print("Ошибка введены не верные цвета")
elif color1==color2:
    print("Один и тот же цвет")
else:
    #Определяем получившийся цвет
    if (color1=="красный" and color2 == "синий") or (color1 == "синий" and color2 == "красный"):
    print("Получится фиолетовый цвет")
    elif (color1=="красный" and color2 == "желтый") or (color1 == "желтый" and color2 == "красный"):
        print("Получится оранжевый цвет")
    elif (color1 == "желтый" and color2 == "синий") or (color1 == "синий" and color2 == "желтый"):
        print("Получится зеленый цвет")




