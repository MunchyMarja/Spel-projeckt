#STORYLINE...
import modul_planet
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

def fraga_stats():
    svar_stats = input("Vill du se dina stats? [ja/nej]: ").lower()

    if svar_stats == "ja":
        visa_stats()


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

    modul_demo.print_slow("Du måste göra ett val. Det finns inga bra eller dåliga val, bara konsekvenser. Vilken planet vill du börja på?")
 

    print("[A]: Isplaneten [B]: Stenplaneten [C]: Eldplaneten")


# valj_planet()

#hgedfuerhf
def valj_planet():
    valda_planeter = []

    modul_demo.print_slow("Nu börjar äventyret!")
    modul_demo.print_slow("Vilken planet vill du börja på?")

    print("\n[A]: Isplaneten")
    print("[B]: Stenplaneten")
    print("[C]: Eldplaneten")

    while len(valda_planeter) < 3:

        if len(valda_planeter) > 0:
            kvarvarande = []

            if "A" not in valda_planeter:
                kvarvarande.append("[A]: Isplaneten")

            if "B" not in valda_planeter:
                kvarvarande.append("[B]: Stenplaneten")

            if "C" not in valda_planeter:
                kvarvarande.append("[C]: Eldplaneten")

            print("\nVilken planet vill du besöka härnäst?")
            print(" ".join(kvarvarande))

        svar = input("Välj A, B eller C: ").upper()

        if svar == "A" and "A" not in valda_planeter:
            valda_planeter.append("A")
            modul_planet.isplanet(spelare, max_vapen, visa_stats, fraga_stats)

        elif svar == "B" and "B" not in valda_planeter:
            valda_planeter.append("B")
            modul_planet.stenplanet(spelare, max_vapen, visa_stats, fraga_stats)

        elif svar == "C" and "C" not in valda_planeter:
            valda_planeter.append("C")
            modul_planet.eldplanet(spelare, max_vapen, visa_stats, fraga_stats)

        else:
            print("Ogiltigt val, försök igen!")

    print("\nDu har besökt alla planeter!")
    print("Nu är det helvetesplaneten kvar...")
    helvetesplanet(spelare, visa_stats)
    print("Du har dessa planeter kvar.")
    print(" ".join(kvarvarande))

    svar = input("Välj A, B eller C: ").upper()

    if svar == "A" and "A" not in valda_planeter:
        valda_planeter.append("A")
        modul_planet.isplanet(spelare, max_vapen, visa_stats, fraga_stats)

    elif svar == "B" and "B" not in valda_planeter:
        valda_planeter.append("B")
        modul_planet.stenplanet(spelare, max_vapen, visa_stats, fraga_stats)

    elif svar == "C" and "C" not in valda_planeter:
        valda_planeter.append("C")
        modul_planet.eldplanet(spelare, max_vapen, visa_stats, fraga_stats)

    else:
        print("Ogiltigt val, försök igen!")

    print("Du har besökt alla planeter! Nu är det helvetesplaneten kvar...")
    helvetesplanet(spelare, visa_stats)


def helvetesplanet(spelare, visa_stats):
    print("\n Du anländer rill helvetesplaneten.")
    print("Värmen är outhärdlig och marken är täckt av lava...")

    print("\nPlötsligt ser du ett starkt ljus framför dig.")
    print("En genomskinlig gestalt börjar ta form.")

    modul_demo.print_slow("Det är din pappa... hans själ har hittat dig!")

    modul_demo.print_slow("Pappa: Min dotter... jag har väntat på dig.")

    modul_demo.print_slow("Pappa: Zargoth tog mitt liv, men han ska inte få ta ditt. Ta emot denna stjärna. Den innehåller min sista kraft.")

    print("\nDin pappas själ ger sig en lysande stjärna.")
    print("Stjärnan förvandlas till ett mäktigt vapen!")

    fick_vapen = lagg_till_vapen(
        "Pappas stjärna", 100, spelare["inventory"],max_vapen
    )

    if fick_vapen:
        print("Pappas stjärna har lagts till i ditt inventory ")
    else:
        print("Ditt inventory är fullt och du kan inte ta emot vapnet.")

    print("\nPlötsligt hörs ett högt vrål...")
    print("ZARGOTH HAR DYKT UPP!")
    print("Det är samma alien som dödade din pappa.")

    strids_svar = input("\nVill du slås mot Zargoth? [ja/nej]:").lower()

    if strids_svar != "ja":
        print("\nDu tvekar inför striden.")
        print("Zargoth attackerar och förstör ditt rymdskepp.")
        print("ZARGOTH VANN! SPELET ÄR SLUT.")
        return False

# Här börjar bossfighten
    boss_hp = 100

    print("\nBOSSFIGHT BÖRJAR!")

    while boss_hp > 0 and spelare["hp"] > 0:
        print("\n1. Attackera")
        print("2. Visa stats")

        val = input("Vad vill du göra? ")

        if val == "1":

            if spelare["inventory"]:
                skada = max(
                    vapen["damage"] for vapen in spelare ["inventory"]
                )
            else:
                skada = 10

        boss_hp -= skada
        print(f"Du attackerar Zargoth och gör {skada} skada!")

        if boss_hp > 0:
            spelare["hp"] -= 2
            print("Zargoth attackerar dig")
            print(" förlorar 2 HP.")

        elif val == "2":
            visa_stats()

        else:
            print("Ogiltigt val!")
                  
        print("Zargoths HP:", max(0, boss_hp))
        print("Dina HP:", max(0, spelare["hp"]))

    if spelare["hp"] <= 0:
        print("\nZargoth har besegrat sig.")
        print("SPELET ÄR SLUT.")
        return False

    print("\nDU HAR BESEGRAT ZARGOTH!")
    print("Din pappa kan äntligen vila i frid.")
    print("Du har räddat galaxen!")

    return True


