

def lagg_till_vapen(namn, styrka, inventory, max_vapen):
    nytt_vapen = [namn, styrka]
    
    if len(inventory) < max_vapen:
        inventory.append(nytt_vapen)
        print(namn + " Har lagts till i dit inventory!")
        return True 
            
    else: #om man inte har plats
        print("Ditt inventory är fullt!")
        
        svagaste_index = 0

        for i in range(1, len(inventory)):
            if inventory[i][1] < inventory[svagaste_index][1]:
                svagaste_index = i

        print("Ditt svagaste vapen är:", inventory[svagaste_index][0])

        svar = input("Vill du byta ut det mot ditt nya vapen? [ja/nej]? ").lower()

        if svar == "ja":
            inventory[svagaste_index] = nytt_vapen
            print("Du har bytt ut ditt gamla vapen mot", namn)
            return True

        elif svar == "nej":
            print("Du behåller dina nuvarande vapen")
            return False 

        else: 
            print("Ogilltigt svar du behåller dina nuvarande vapen.")
            return False 

#qwertykjedhrkuj
