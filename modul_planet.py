
from modul_inventory import lagg_till_vapen
max_vapen = 3


def isplanet(spelare, max_vapen, visa_stats, fraga_stats):
    print("Du anländer på en isig planet.")

    svar = input("Du hittar en fryst kista, vill du öppna den? [ja/nej]: ").lower()

    if svar == "ja":
        print("Grattis! Du har hittat ett vapen!")

        fick_vapnet = lagg_till_vapen(
            "Isvapen", 50, spelare["inventory"], max_vapen
        )

        if fick_vapnet:
            damage = 50
        else:
            damage = 25

    elif svar == "nej":
        print("Synd, du går vidare...")
        damage = 25

    else:
        print("Ojdå, det var inte så bra. Testa igen.")
        return

    svar_stats = input("Vill du se dina stats? [ja/nej]: ").lower()

    if svar_stats == "ja":
        visa_stats()

    print("\nPlötsligt dyker ett ismonster upp!")

    monster_hp = 100
    slag = 0

    while monster_hp > 0:
        svar = input("Vill du slåss mot ismonstret? [ja/nej]: ").lower()

        if svar == "ja":
            monster_hp -= damage
            slag += 1

            if monster_hp < 0:
                monster_hp = 0

            print("Du attackerar ismonstret!")
            print("Monstrets HP:", monster_hp)

        else:
            print("Du måste besegra ismonstret för att gå vidare!")

    print("\nDu besegrade ismonstret!")
    print("Du behövde slå", slag, "gånger.")


            
def stenplanet(spelare, max_vapen, visa_stats, fraga_stats):
    print("Du anländer till stenplaneten.")

    svar = input("Du hittar en stenkista, vill du öppna den? [ja/nej]: ").lower()

    if svar == "ja":
        print("Grattis! Du har hittat ett vapen!")

        fick_vapnet = lagg_till_vapen(
            "Stenvapen", 40, spelare["inventory"], max_vapen
        )

        if fick_vapnet:
            damage = 40
        else:
            damage = 25

    elif svar == "nej":
        print("Synd, du går vidare...")
        damage = 25

    else:
        print("Ogiltigt svar, försök igen.")
        return

    svar_stats = input("Vill du se dina stats? [ja/nej]: ").lower()

    if svar_stats == "ja":
        visa_stats()

    print("\nPlötsligt dyker ett stenmonster upp!")
    monster_hp = 100
    slag = 0

    while monster_hp > 0:
        svar = input("Vill du slåss mot stenmonstret? [ja/nej]: ").lower()

        if svar == "ja":
            monster_hp -= damage
            slag += 1

            if monster_hp < 0:
                monster_hp = 0

            print("Du attackerar stenmonstret!")
            print("Monstrets HP:", monster_hp)

        else:
            print("Du måste besegra stenmonstret för att gå vidare!")

    print("\nDu besegrade stenmonstret!")
    print("Du behövde slå", slag, "gånger.")

        
def eldplanet(spelare, max_vapen, visa_stats, fraga_stats):
    print("Du anländer på en varm och brinnande planet. Akta dig för lavan.")
    print("En vulkan får utbrott och flera hundra lava fnuttar flyger ut. De tar form.")

    print("Lavafigurerna närmar sig. Det ligger ett vapen på marken.")
    svar_eld = input("Vill du ta upp vapnet? [ja/nej]").lower()

    if svar_eld == "ja":
    print("Du väljer att ta upp det nya vapnet!")

    fick_vapnet = lagg_till_vapen(
        "Eldvapen", 50, spelare["inventory"], max_vapen
    )
    
    elif svar_eld == "nej":
    print("Du väljer att behålla ditt nuvarande vapen.")
    
    else:
    print("Ogiltigt svar!")
    return

    svar_stats = input("Vill du se dina stats? [ja/nej]: ").lower()

    if svar_stats == "ja":
        visa_stats()

    print("Eld mostrerna attackerar, gör dig beredd!")

    monster_hp = 200
    slag = 0

   if spelare["inventory"]:
    damage = max(vapen[1] for vapen in spelare["inventory"])
    
    else:
    damage = 25
        
    while monster_hp > 0:
        svar = input("Vill du slåss mot monstrerna? [ja/nej]").lower()
        print("monstrerna har sammanlagt 250 hp")

        if svar == "ja":
            monster_hp -= damage
            slag += 1

            if monster_hp < 0:
                monster_hp = 0

            print("Du attackerar eld monsterna!")
            print("Monstrets HP:", monster_hp)

        else:
            print("Du måste besegra alla för att gå vidare!")

    print("Du besegrade eld monstrerna!")
    print("Du behövde slå", slag, "gånger.")
    #qwe
