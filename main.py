# commented out


# def print_hi(name):
#     # Use a breakpoint in the code line below to debug your script.
#     print(f'Miesiac w ktorym sie ucze to {name}')  # Press Ctrl+F8 to toggle the breakpoint.
#
#
# # Press the green button in the gutter to run the script.
# if __name__ == '__main__':
#     print_hi('pazdziernik 2026')

# See PyCharm help at https://www.jetbrains.com/help/pycharm/

print("Witamy ma zajeciach z PY DEV w pazdzierniku 2026")
print("Moj program sprawdza czy jestes pelnoletni")

# v 1.1 aplikacji
restricted_countries = {
	 "Albania":	18,
	 "Armenia":	18,
	 "Azerbejdzan": 18,
	 "Bialorus":	18,
	 "Bulgaria":	18,
	 "Chorwacja":	18,
	 "Honduras":	18,
	 "Wegry":	18,
	 "Kazachstan":	21,
	 "Kosowo":	18,
	 "Kuwejt":	18,
	 "Kirgistan":	18,
	 "Litwa":	18,
	 "Lotwa":	18,
	 "Norwegia": 	16,
	 "Polska": 	18,
	 "Rumunia": 	18,
	 "Rosja":	18,
	 "Turcja":	18,
	 "Uzbekistan":	18
}

age = input("Podaj wiek: ")
sex = input("Podaj plec: ")
container = input("Podaj opakowanie: ")
country = input("Podaj kraj: ")
if age.isdigit() != False:
    age = int(age)
    restricted_age = 0
    if country.strip() not in restricted_countries.keys():
        pass
    else:
        restricted_age = restricted_countries[country.strip()]
    if age >= restricted_age:
        if age >= 120:
            exit("nieprawidlowy wiek")

        print("Prosze bardzo")
        if age >= 18:
            if sex.strip() == "kobieta":
                print("Moze zechcialabys alkoholizowanego drinka?")
            else:
                print("Moze zechcialbys alkoholizowanego drinka?")
        if 50 < age <= 60:
            if sex.strip() == "kobieta":
                print("Warning! Badz ostrozna z kofeina!")
            else:
                print("Warning! Badz ostrozny z kofeina!")
        if 60 < age < 120:
            print("Warning! Odradzamy energetyki!")

        if container.strip().lower() == "butelka":
            print("Opakowanie jest zwrotne.")
        elif container.strip().lower() == "puszka":
            print("Opakowanie nie jest zwrotne.")
    else:
        print("Odmowa")
else:
    exit("Nieprawidlowy wiek")






