#1. Mini-kalkulator: Napisz program, który prosi użytkownika o podanie dwóch liczb, a
# następnie wyświetla wynik ich dodawania, odejmowania, mnożenia i dzielenia. Pamiętaj o
# konwersji typów z input()

def task1():
    def add(a, b):
        return a + b

    def subtract(a, b):
        return a - b

    def multiply(a, b):
        return a * b

    def divide(a, b):
        if b == 0:
            return "Error: Division by zero is not allowed."
        else:
            return a / b
    try:
        a = int(input("Enter first number: "))
        b = int(input("Enter second number: "))

        add_result = add(a, b)
        subtract_result = subtract(a, b)    
        multiply_result = multiply(a, b)
        divide_result = divide(a, b)

        print(f"Addition: {add_result}")
        print(f"Subtraction: {subtract_result}")
        print(f"Multiplication: {multiply_result}")
        print(f"Division: {divide_result}")

    except ValueError:
        print("Error: Please enter valid integers.")

#2.  Identyfikator obiektu: Utwórz trzy zmienne ( a , b , c ) z tą samą wartością 256 . Sprawdź
# i wyświetl ich id() . Następnie utwórz trzy zmienne z wartością 257 i również sprawdź ich
# id() . Czy widzisz różnicę w zachowaniu Pythona? Wyjaśnij dlaczego w komentarzu

def task2():
    a = 256
    b = 256
    c = 256

    print(f"ID of a: {id(a)}")
    print(f"ID of b: {id(b)}")  
    print(f"ID of c: {id(c)}")

    a = 257
    b = 257
    c = 257

    print(f"ID of a: {id(a)}")
    print(f"ID of b: {id(b)}")
    print(f"ID of c: {id(c)}")

# Rozw: W Pythonie, liczby całkowite od -5 do 256 są "internowane", co oznacza, że są przechowywane w pamięci jako pojedyncze obiekty. Dlatego zmienne a, b i c, które mają wartość 256, wskazują na ten sam obiekt w pamięci (mają ten sam id). Jednak liczby większe niż 256 nie są internowane, więc każda zmienna z wartością 257 wskazuje na inny obiekt w pamięci (mają różne id).

# 3.Porównanie is vs == : Utwórz dwie różne listy lista1 = [1, 1] i lista2 = [1, 1] .
# Sprawdź wynik porównania lista1 is lista2 oraz lista1 == lista2 . Wyświetl wyniki
# i w komentarzu wyjaśnij, dlaczego są różne

def task3():
    lista1 = [1, 1]
    lista2 = [1, 1]
    print(f"lista1 is lista2: {lista1 is lista2}")
    print(f"lista1 == lista2: {lista1 == lista2}")


#Rozw: Porównanie "is" sprawdza, czy lista1 i lista2 są tym samym obiektem w pamięci (czy wskazują na ten sam adres), co zwraca False, ponieważ są to dwie różne listy. Natomiast porównanie "==" sprawdza, czy zawartość obu list jest taka sama, co zwraca True, ponieważ obie listy mają te same elementy [1, 1].

# 4 Formatowanie print() : Napisz program, który wyświetli listę zakupów:
# "jajka,mleko,chleb" . Użyj funkcji print() z trzema argumentami tekstowymi i
# odpowiednio ustawionym parametrem sep

def task4():
    print("jajka", "mleko", "chleb", sep=", ")

# 5.Wejście w jednej linii: Użyj funkcji print() i jej parametru end , aby zadać pytanie i
# pozwolić użytkownikowi odpowiedzieć w tej samej linii. Przykład: Podaj swoje imię:
# [tutaj użytkownik wpisuje]

def task5():
    print("Podaj swoje imię: ", end="")
    imie = input()
    print("Cześć,", imie)

# 6 .Prawda czy fałsz?: Napisz program, który prosi użytkownika o wpisanie dowolnego tekstu.
# Następnie, używając konwersji na bool , sprawdź, czy wpisany tekst jest "prawdziwy"
# (niepusty) i wyświetl odpowiedni komunikat

def task6():
    tekst = input("Wpisz dowolny tekst: ")
    if tekst:
        print("Wpisany tekst jest prawdziwy (niepusty).")
    else:    
        print("Wpisany tekst jest fałszywy (pusty).")

# 7. Błąd konwersji: Napisz program, który świadomie spróbuje przekonwertować słowo
# "Python" na liczbę całkowitą. Uruchom go, zobacz błąd ValueError , a następnie
# "napraw" program, umieszczając błędną linię w komentarzu i dodając wyjaśnienie, dlaczego
# kod nie działał
#def task7():
#   int("Python")  # Ta linia powoduje błąd ValueError, ponieważ "Python" nie jest liczbą całkowitą i nie można jej przekonwertować na int.

# 8. Obliczanie wieku psa: Przyjmuje się, że pierwszy rok życia psa to 15 ludzkich lat, drugi to  9, a każdy kolejny to 5. Napisz program, który pyta o wiek psa w latach, a następnie oblicza i wyświetla jego wiek w "ludzkich" latach.

def task8():
    try:
        dog_age = int(input("Podaj wiek psa w latach: "))


        if dog_age == 1:
            human_age = 15
        elif dog_age == 2:
            human_age = 15 + 9
        elif dog_age > 2:
            human_age = 15 + 9 + (dog_age - 2) * 5


        print(f"Wiek psa w ludzkich latach: {human_age}")
       
    except ValueError:
        print("Error: Please enter a valid integer for the dog's age.")


# 9. Identyfikator po zmianie: Utwórz zmienną x = 10 . Wyświetl jej id() . Następnie przypisz do x nową wartość x = x + 1 . Ponownie wyświetl id() . Czy identyfikator się zmienił? Dlaczego? Odpowiedz w komentarzu.

def task9():
    x = 10
    print(f"ID of x before change: {id(x)}")
    x = x + 1
    print(f"ID of x after change: {id(x)}")


# Identyfikator się zmienił, ponieważ w Pythonie liczby całkowite są niemutowalne (immutable). Gdy przypisujemy nową wartość do zmiennej x, tworzony jest nowy obiekt w pamięci, a zmienna x wskazuje na ten nowy obiekt.

def oblicz_pole_prostokata(a, b):
    """
    Calculates the area of a rectangle given its width and height.
   
    :param a: width of the rectangle
    :param b: height of the rectangle
    :return: area of the rectangle
    """
    # Calculating the area by multiplying width and height
    pole = a * b
    # Returning the calculated area
    return pole
    bok_a = 10
    bok_b = 20
    wynik = oblicz_pole_prostokata(bok_a, bok_b)
    print(f"Pole prostokąta o bokach {bok_a} i {bok_b} wynosi {wynik}.")
