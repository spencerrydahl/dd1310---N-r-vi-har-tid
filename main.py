def träffbokning():
    print("Du har valt att skapa en träff.")
    namn = input("Vad vill du att träffen ska heta?: ")


def main():
    try:
        val = int(input("Hej! Nedan kan du välja nummret du vill ha: \n"
                        "1. Skapa en träff\n"
                        "2. Ange när du kan\n"
                        "3. Summering av träffar\n"
                        "4. Avlsuta och spara programmet"))
    except ValueError:
        print("Ogiltigt val. Vänligen välj ett nummer mellan 1 och 4.")
        return
    match val:
        case 1:
            träffbokning()
        case 2:
            print("Du har valt att ange när du kan.")
        case 3:
            print("Du har valt att summera träffar.")
        case 4:
            print("Programmet avslutas och sparas.")
        case _:
            print("Ogiltligt val")
            return
if __name__ == "__main__":
    main()
