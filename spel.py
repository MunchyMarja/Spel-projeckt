#STORYLINE...
from modul_planet import *
import modul_demo 
from modul_inventory import lagg_till_vapen
inventory = []
max_vapen = 3

spelare = {
    "namn": "Hjälten",
    "hp": 10,
    "inventory": []
}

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
    svar = input("Välj A, B, eller C: ").upper()
    if svar == "A":
        isplanet(spelare)
        print(spelare["namn"])

    elif svar == "B":
        stenplanet()

    elif svar == "C":
        eldplanet()

    else: 
        print("Ogilltigt val, försök igen!")

def helvetesplanet():
        print("Det här är inte okej. Du skickas till helvetet.")

    
modul_demo.print_slow("Du måste göra ett val. Det finns inga bra eller dåliga val, bara konsekvenser. Vilken planet vill du börja på?")
print("[A]: Isplaneten" \
" [B]: Stenplaneten" \
" [C]: Eldplaneten")   

valj_planet()