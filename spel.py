#STORYLINE...
from modul_planet import *
import modul_demo 
from modul_inventory import lagg_till_vapen
inventory = []
max_vapen = 3

spelare = {
    
    "namn": "Hjälten",
    "hp": 10,
    "inventory": [],
    "har_isvapen": False

}


def visa_stats():
    print("\n===== HJÄLTENS STATS =====")
    print("Health:", spelare["hp"], "/ 10")
    print("Inventory:")

    if len(spelare["inventory"]) == 0:
        print("Du har inga vapen.")

    else:
        for vapen in spelare["inventory"]:
            print(vapen[0], "- Styrka:", vapen[1])

    print("==========================")


# modul_demo.print_slow("Du är den utvalde.")
# modul_demo.print_slow("Universum behöver din hjälp.")
# while True:
#     try:    
#         svar = input("Är du redo? [ja/nej] ")
#         if svar == "Ja" or svar == "ja":
#             modul_demo.print_slow("Nu börjar äventyret. Gör dig redo att rädda universum!")
#             break
#         elif svar == "Nej" or svar == "nej":
#             print("game over")
#             break

#     except:
#         print("Något gick fel.")


def valj_planet():
    valda_planeter = []

    while len(valda_planeter) < 3:
        kvarvarande = []

        if "A" not in valda_planeter:
            kvarvarande.append("[A]: Isplaneten")
        if "B" not in valda_planeter:
            kvarvarande.append("[B]: Stenplaneten")
        if "C" not in valda_planeter:
            kvarvarande.append("[C]: Eldplaneten")

        print("Du har dessa planeter kvar.")
        print(" ".join(kvarvarande))
        

        svar = input("Välj A, B, eller C: ").upper()
        if svar == "A" and "A" not in valda_planeter:
            valda_planeter.append("A")
            isplanet(spelare, max_vapen, visa_stats)
            print(spelare["namn"])

        elif svar == "B" and "B" not in valda_planeter:
            valda_planeter.append("B")
            stenplanet()

        elif svar == "C" and "C" not in valda_planeter:
            valda_planeter.append("C")
            eldplanet()

        else: 
            print("Ogilltigt val, försök igen!")

print("Du har besökt alla planeter! Nu är det helvetesplaneten kvar...")

def helvetesplanet():
        print("Här på helvetesplaneten finns bossen, hoppas du är redo...")
        
        modul_demo.print_slow("Du måste göra ett val. Det finns inga bra eller dåliga val, bara konsekvenser. Vilken planet vill du börja på?")
        
        print("[A]: Isplaneten" \
        " [B]: Stenplaneten" \
        " [C]: Eldplaneten")   
    
        
valj_planet()

#hgedfuerhf