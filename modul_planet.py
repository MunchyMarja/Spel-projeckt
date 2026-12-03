
from modul_inventory import lagg_till_vapen
max_vapen = 3


def isplanet(spelare):
    # spelare["namn"] = "Hjälten har varit på isplaneten"
    print("Du anländer på en isigt planet.")
     
    har_isvapen = False

    svar = input("Du hittar en fryst kista, vill du öppna den? [ja/nej]").lower()

    if svar == "ja" or svar == "Ja":
        print("Grattis! Du har hittat ett vapen!")
        damage = 50

        lagg_till_vapen("Isvapen", 50, spelare["inventory"], max_vapen)
        spelare["har_isvapen"] = True

    elif svar == "nej" or svar == "Nej":
        print("Synd, du går vidare...")
        damage = 25

    else:
        print("Ojdå, det var inte så bra. Testa igen.")
        return

    print("Plötsligt dyker ett ismonster upp!")

    monster_hp = 100
    slag = 0

    if har_isvapen:
        damage = 50
    else:
        damage = 25

    while monster_hp > 0:
        svar = input("Vill du slåss mot ismonstret? [ja/nej]").lower()
        print("Ismonstret har 100 hp")

        if svar == "ja":
            monster_hp -= damage
            slag += 1

            if monster_hp < 0:
                monster_hp = 0

            print("Du attackerar ismonstret!")
            print("Monstrets HP:", monster_hp)

        else:
            print("Du måste besegra ismonstret för att gå vidare!")

    print("Du besegrade ismonstret!")
    print("Du behövde slå", slag, "gånger.")

        

        

             

def stenplanet():
    print("Du anländer på en bucklig och hård planet. Det är många steniga kullar omkring dig. Plötsligt börjar några av stenarna")
   
   har_stenvapen= False

    svar_sten = input("Du hittar en grotta och ser något som lyser. Vill du ta saken? [ja/nej] ").lower()
    
    if svar_sten == "ja" or svar_sten == "Ja":
        print("Grattis! Du hittade ett lysande vapen.")
        damage = 50

        lagg_till_vapen("stenvapen", 50, spelare["inventory"], max_vapen)
        spelare["har_stenvapen"] = True

    elif svar_sten == "nej" or svar_sten == "Nej":
        print("Synd, du går vidare...")
        damage = 25

    else:
        print("Ojdå, det var inte så bra. Testa igen.")
        return

    print("Plötsligt dyker stenbumlingar upp, de formar sig och blir till monster!")

    monster_hp = 200
    slag = 0

    if har_stenvapen:
        damage = 50
    else:
        damage = 25
        
    while monster_hp > 0:
        svar = input("Vill du slåss mot monstrerna? [ja/nej]").lower()
        print("monstrerna har sammanlagt 200 hp")

        if svar == "ja":
            monster_hp -= damage
            slag += 1

            if monster_hp < 0:
                monster_hp = 0

            print("Du attackerar sten monstrerna!")
            print("Monstrets HP:", monster_hp)

        else:
            print("Du måste besegra alla för att gå vidare!")

    print("Du besegrade sten monstrerna!")
    print("Du behövde slå", slag, "gånger.")

        
def eldplanet():
    print("Du anländer på en varm och brinnande planet. Akta dig för lavan.")
    print("En vulkan får utbrott och flera hundra lava fnuttar flyger ut. De tar form.")

    print("Lavafigurerna närmar sig. Det ligger ett vapen på marken.")
    svar_eld = input("Vill du ta upp vapnet eller använda isvapen? [ja/nej]").lower()
    
    if svar_eld == "ja" or svar_eld == "Ja":
        print("du använder ditt isvapen. Den ger mer danage.")
        damage = 60

        lagg_till_vapen("isvapen", 60, spelare["inventory"], max_vapen)
        spelare["har_isvapen"] = True
        
        inventory.append("Isvapen")

    elif svar_eld == "nej" or svar_eld == "Nej":
        print("Du väljer att ta upp det nya vapnet som ger mindre damage.")
        damage = 50

    else:
        print("Ojdå det där var inte så bra. Testa igen")
        return 

print("Eld mostrerna attackerar, gör dig beredd!")

    monster_hp = 200
    slag = 0

    if har_isvapen:
        damage = 60
    else:
        damage = 50
        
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
