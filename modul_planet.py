
from modul_inventory import lagg_till_vapen
inventory = []
max_vapen = 3


def isplanet(spelare):
    spelare["namn"] = "Hjälten har varit på isplaneten"
    print("Du anländer på en isigt planet.")
     
    har_isvapen = False

    svar = input("Du hittar en fryst kista, vill du öppna den? [ja/nej]").lower()

    if svar == "ja" or svar == "Ja":
        print("Grattis! Du har hittat ett vapen!")
        damage = 30

        lagg_till_vapen("Isvapen", 30, inventory, max_vapen)
        spelare.har_isvapen = True

    elif svar == "nej" or svar == "Nej":
        print("Synd, du går vidare...")
        damage = 10

    else:
        print("Ojdå, det var inte så bra. Testa igen.")
        return

    print("/nPlötsligt dyker ett ismonster upp!")
     
    monster_hp = 100   
    slag = 0
        
    while monster_hp > 0:
        monster_hp -= damage
        slag += 1

        if monster_hp < 0:
            monster_hp = 0

        print("Du attackerar ismonstret!")
        print("Monstrets HP:", monster_hp)

        print("Du besegrade ismonstret!")
        print("Du behövde slå", slag, "gånger.")

        

        

             

def stenplanet():
    print("Du anländer på en bucklig och hård planet. Det är många steniga kullar omkring dig. Plötsligt börjar några av stenarna")
    svar_sten = input("Du hittar en grotta och ser något som lyser. Vill du ta saken? [ja/nej] ").lower()
    if svar_sten == "ja" or svar_sten == "Ja":
        print("Grattis! Du hittade ett lysande vapen")
        inventory.append("stenvapen")

    elif svar_sten == "nej" or svar_sten == "Nej":
        print("Synd, du går vidare...")
    else:
        print("Du dog.")
        
def eldplanet():
    print("Du anländer på en varm och brinnande planet. Akta dig för lavan. En vulkan får utbrott och flera hundra lava fnuttar flyger ut. De tar form.")
    svar_eld = input("Lavafigurerna närmar sig. Vill du försöka fly? [ja/nej]").lower()
    if svar_eld == "ja" or svar_eld == "Ja":
        print("Du går till attack.")
        inventory.append("Isvapen")

    elif svar_eld == "nej" or svar_eld == "Nej":
        print("Du springer därifrån.")

    else:
        print("Du dog")