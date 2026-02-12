# S1 Wyświetl trzy produkty w jednej linii oddzielone znakiem " | " za pomocą jednego print() z
#parametrem sep

def task1():
    print("produkt1", "produkt2", "produkt3", sep="|") 

# S2: Program pyta o liczbę kilometrów. Wyświetla wynik w metrach, centymetrach i milimetrach.
# Wskazówka: 1 km = 1000 m = 100000 cm = 1000000 mm. Użyj float(input(...)) i f-stringów.

def task2():    
    distance_km = float(input("Podaj liczbę km"))

    distance_m = distance_km * 1000
    distance_cm = distance_m * 100
    distance_mm = distance_cm * 10

    print(f"Dystans w metrach: {distance_m}")
    print(f"Dystans w centymetrach: {distance_cm}")
    print(f"Dystans w milimetrach: {distance_mm}")

# S3: Łańcuch konwersji
# Utwórz zmienną tekst = "25". Zamień na int, potem na float, potem na bool, potem z powrotem
# na str. Na każdym kroku wyświetl wartość i typ.
# Wskazówka: Użyj type() na każdym kroku.

def task3():
    text = '25'
    print(text, type(text))
    text_int = int(text)
    print(text_int, type(text_int))
    text_float = float(text)
    print(text_float, type(text_float))
    text_bool = bool(text)
    print(text_bool, type(text_bool))
    text_string = str(text_bool)
    print(text_string)

# S4. Program pyta o temperaturę ciała. Wyświetla:
# poniżej 36.0: "Hipotermia"
# od 36.0 do 37.0: "Norma"
# od 37.1 do 38.0: "Stan podgorączkowy"
# powyżej 38.0: "Gorączka"
# Wskazówka: Użyj if/elif/elif/else z porównaniami.

def task4():
    temp = float(input("Podaj temperaturę ciała: "))

    if temp < 36.0:
        print("Hipotermia")
    elif 36.0 <= temp < 37.0:
        print("Norma")
    elif 37.0 <= temp < 38.0:
        print("Stan podgorączkowy")
    elif 38 <= temp:
        print("Gorączka")

# S5. Utwórz dwie zmienne a = 100 i b = 100. Sprawdź a is b i a == b. Powtórz dla a = 1000 i b =
# 1000. Powtórz dla a = "hello" i b = "hello". Wyświetl wyniki id() i porównań.
# Wskazówka: Małe liczby i krótkie stringi mogą współdzielić obiekt. Duże liczby raczej nie

def task5():
    print("zadanie")
    a = 100
    b = 100
    print(a is b)
    print(a == b)
    print(f"ID a {id(a)}")
    print(f"ID b {id(b)}")

# S6: Sprawdzacz pustości
#Program pyta użytkownika o imię, wiek i miasto. Dla każdego pola sprawdza, czy użytkownik
#wpisał coś (bool konwersja). Wyświetla podsumowanie: które pola wypełniono, a które
#zostawiono puste.

def task6():
    firstname = input("Podaj imię: ")
    age = input("Podaj swój wiek w latach: ")
    city = input("Podaj miasto: ")

    if firstname and age and city:
        print("Wypełniłeś wszystkie pola.")

    if firstname:
        print("Pole imię jest wypełnione.")
    else:
        print("Pole imię jest puste.")

    if age:
        print("Pole wiek jest wypełnione.")
    else:
        print("Pole wiek jest puste.")

    if city:
        print("Pole miasto jest wypełnione.")
    else:
        print("Pole miasto jest puste.")

# S7. Napisz funkcję oblicz_objetosc(a, b, c) z docstringiem, która oblicza objętość prostopadłościanu.
# Wywołaj ją z wartościami 3, 4, 5 i wyświetl wynik.
# Wskazówka: Patrz sekcja 2.2. Objętość = a * b * c. Dodaj docstring opisujący parametry.
def task7():
    def oblicz_objectosc(a, b, c):
        """
        Takes dimensions of the cuboid and return its volume.
        
        :param a: length of the base of the cuboid
        :param b: width of the base of the cuboid
        :param c: height of the cuboid
        """
        return a*b*c

    print(f"Objętośc prostopadłościanu wynosi: {oblicz_objectosc(3, 4, 5)}")

# S8. Program pyta o dwie liczby i operację (+, -, *, /). Wyświetla wynik. Jeśli użytkownik wybierze
# dzielenie i poda 0 jako drugą liczbę, wyświetla komunikat "Nie można dzielić przez zero!"
# zamiast wyniku.
# Wskazówka: Sprawdź warunek b == 0 PRZED wykonaniem dzielenia. Użyj if/elif/else

def task8():
    a = float(input("Podaj pierwszą liczbe"))
    b = float(input("Podaj drugą liczbe"))

    operation = input("Podaj symbol operacji: +, -, * lub /")

    if operation == '+':
        print(a + b)
    elif operation == '-':
        print(a - b)
    elif operation == '*':
        print(a * b)
    elif operation == '/':
        if b != 0:
            print(a / b)
        else:
            print("Nie można dzielić przez 0!")

# S9: Utwórz zmienną x = 10. Wyświetl id(x). Wykonaj x = x + 0 (dodaj zero). Wyświetl id(x)
# ponownie. Czy się zmienił? A teraz utwórz listę y = \[1, 2\]. Wyświetl id(y). Dodaj element:
# y.append(3). Wyświetl id(y). Czy się zmienił? Wyjaśnij różnicę w komentarzu.
# Wskazówka: int jest niemutowalny — nawet x + 0 tworzy nowy obiekt. Lista jest mutowalna —
# append() zmienia ten sam obiekt.

def task9():
    x = 10
    print(f"ID x {id(x)}")

    x = x + 0 
    print(f"ID x {id(x)}")

    y = [1, 2]
    print(f"ID y {id(y)}")

    y.append(3)
    print(f"ID y {id(y)}")

# S10: Mini-projekt: Ankieta z podsumowaniem
# Program pyta o imię, wiek i ulubiony kolor. Zapisuje dane w zmiennych. Wyświetla:
# Podsumowanie danych w czytelnym formacie (z f-stringami)
# Typy wszystkich zmiennych (za pomocą type())
# id() zmiennej z imieniem przed i po zamianie na wielkie litery (.upper())

# Komentarz wyjaśniający, czy id się zmienił i dlaczego
# Wskazówka: String jest niemutowalny — .upper() tworzy NOWY obiekt, więc id się zmieni.

def task10():
    firstname = input("Podaj swoje imię: ")
    age = int(input("Podaj swój wiek "))
    colour = input("Podaj swój ulubiony kolor")

    print(f"Masz na imię {firstname}, masz {age} lat, a Twój ulubiony kolor to: {colour}")
    print(f"Imię - typ {type(firstname)}, wiek - typ {type(age)}, kolor - typ {type(colour)}")
    print(f"Imię - id {id(firstname)}")

    firstname = firstname.upper()

    print(f"Imię - id po zmianie na duże litery: {id(firstname)}")

    #Id jest inne, ponieważ String jest niemutowalny — .upper() tworzy NOWY obiekt, więc id się zmieni.
    
task10()