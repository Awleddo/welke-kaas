geel = input("Is de kaas geel? (ja/nee): ")

if geel == "ja":
    gaten = input("Zitten er gaten in? (ja/nee): ")

    if gaten == "ja":
        duur = input("Is de kaas belachelijk duur? (ja/nee): ")

        if duur == "ja":
            print("De kaas is: Emmenthaler")
        else:
            print("De kaas is: Leerdammer")

    else:
        hard = input("Is de kaas hard als steen? (ja/nee): ")

        if hard == "ja":
            print("De kaas is: Parmigiano Reggiano")
        else:
            print("De kaas is: Goudse kaas")

else:
    schimmel = input("Heeft de kaas blauwe schimmel? (ja/nee): ")

    if schimmel == "ja":
        korst = input("Heeft de kaas korst? (ja/nee): ")

        if korst == "ja":
            print("De kaas is: Blue de Rochbaron")
        else:
            print("De kaas is: Fourme d'Ambert")

    else:
        korst = input("Heeft de kaas korst? (ja/nee): ")

        if korst == "ja":
            print("De kaas is: Camembert")
        else:
            print("De kaas is: Mozzarella")
             