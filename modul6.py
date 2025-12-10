import os

os.system('cls')

# 1. Gör en lista med namn och skriv ut listan med for-loop

print("#1\n")
namelist1 = ["Oskar", "Erik", "Sofia", "Camilla", "Ulrika", "Fredrik"]

for name in namelist1:
    print(name)

input("\nTryck enter för att fortsätta.")

# 2. Ändra ett namn (t.ex. names[0] = "Anne Onym" ändrar första namnet)

print("\n#2")

namelist1[1] = str(input("\nVad vill du kalla Erik?: "))
print()
for name in namelist1:
    print(name) 

input("\nTryck enter för att fortsätta.")

# 3. Använd samma lista och ändra så programmet sparar ett nytt namn med append() och sedan skriver ut nya listan

print("\n#3")

namelist1.append(input("\nSkriv in ett namn du vill lägga till på listan: "))
print()
for name in namelist1:
    print(name)

input("\nTryck enter för att fortsätta.")

# 4. Låt programmet skriva ut antal namn som finns i listan med len()

print("\n#4")

print(f"\nDu har {len(namelist1)} namn i listan.")

input("\nTryck enter för att fortsätta.")

# 5. Prova vad som händer när man tar bort ett namn med pop()

print("\n#5")

input("\nOscar tas bort om du fortsätter! Tryck enter för att fortsätta.")

namelist1.pop(0)
print()
for name in namelist1:
    print(name)

# 6. Använd samma lista och skapa en while-loop som låter folk skriva in hur många namn som helst

print("\n#6")

while True:
    name = input("\nSkriv in ett om namn du vill lägga till. Tryck enter för att fortsätta: ")
    namelist1.append(name)
    if name == "":
        break
    else:
        print()
        for name in namelist1:
            print(name)

# 7. Lägg till möjligheten att ta bort ett namn med funktionen pop()

print("\n#7")

while True:
    removename = int(input("\nSkriv in det nummret för det namn du vill ta bort, Tex 2 för Sofia. Skriv 0 för att avsluta: "))
    
    if removename == 0:
        input("Avslutar...")
        break
    else:
        namelist1.pop(removename-1)
        print()
        for name in namelist1:
            print(name)

# 8. EXTRA: Titta på funktionen remove()


