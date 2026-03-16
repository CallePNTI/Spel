from random import random
from time import sleep
import threading


def instruktioner(): #anger vad spelet går ut på/hur det fungerar
    print("""
███████╗ ██████╗ ████████╗██████╗  ██████╗ ██╗     ██╗     ███████╗
██╔════╝██╔═══██╗╚══██╔══╝██╔══██╗██╔═══██╗██║     ██║     ██╔════╝
█████╗  ██║   ██║   ██║   ██████╔╝██║   ██║██║     ██║     ███████╗
██╔══╝  ██║   ██║   ██║   ██╔══██╗██║   ██║██║     ██║     ╚════██║
██║     ╚██████╔╝   ██║   ██████╔╝╚██████╔╝███████╗███████╗███████║
╚═╝      ╚═════╝    ╚═╝   ╚═════╝  ╚═════╝ ╚══════╝╚══════╝╚══════╝

███╗   ███╗███████╗███████╗████████╗ █████╗ ██████╗ ███████╗███╗   ██╗
████╗ ████║██╔════╝██╔════╝╚══██╔══╝██╔══██╗██╔══██╗██╔════╝████╗  ██║
██╔████╔██║█████╗  ███████╗   ██║   ███████║██████╔╝█████╗  ██╔██╗ ██║
██║╚██╔╝██║██╔══╝  ╚════██║   ██║   ██╔══██║██╔══██╗██╔══╝  ██║╚██╗██║
██║ ╚═╝ ██║███████╗███████║   ██║   ██║  ██║██║  ██║███████╗██║ ╚████║
╚═╝     ╚═╝╚══════╝╚══════╝   ╚═╝   ╚═╝  ╚═╝╚═╝  ╚═╝╚══════╝╚═╝  ╚═══╝
""")
    sleep(4)
    while True:
        instruktioner = input("\nVill du få instruktioner över hur spelet fungerar? (ja/Nej)").lower()
        if instruktioner == "ja":
            print("\nDetta är ett fotbollsspel som går ut på att få så många poäng som möjligt under en viss tid\n")
            sleep(4)
            print("Du kommer få fem olika positioner där du får skjuta med chans att missa\n")
            sleep(4)
            print("Beroende på vart du skjuter kan du få ett visst antal poäng\n")
            sleep(4)
            print("Du får ange hur många som ska spela. Man får turas om att skjuta straff tills tiden är slut\n")
            break
        elif instruktioner == "nej":
            break
        else:
            print("Ange en gång till")

def skapa_spelare():
    spelare = []

    countries = {
        1: "Sverige",
        2: "Danmark",
        3: "Norge",
        4: "Finland",
        5: "Island",
        6: "Spanien",
        7: "England",
        8: "Tyskland",
        9: "Italien",
        10: "Frankrike",
        11: "Portugal",
        12: "Nederländerna",
        13: "Belgien",
        14: "Brasilien",
        15: "Argentina",
        16: "USA",
        17: "Mexiko",
        18: "Australien",
        19: "Schweiz",
        20: "Österrike",
        21: "Kroatien"
    }

    while True:
        antal = int(input("Hur många ska spela? (Max 3): "))
        if 1 <= antal <= 3:
            break
        else:
            print("Det måste vara mellan 1 och 3 spelare")

    for i in range(antal):
        print(f"\n--- Spelare {i + 1} ---")
        namn = input("Ange ditt namn: ")

        print("\nVälj ditt land:")
        for nummer, land in countries.items():
            print(f"{nummer}. {land}")

        while True:
            val_input = input("Ange siffran för ditt land: ")
            if val_input.isdigit():
                val = int(val_input)
                if val in countries:
                    land = countries[val]
                    break
                else:
                    print("Ogiltigt nummer! Försök igen.")
            else:
                print("Du måste skriva en siffra!")

        spelare.append({
            "namn": namn,
            "land": land,
            "poäng": 0
        })

    return spelare

def lore():
    while True:
        print("Det är 1,5 minuter kvar på matchen och du hör hur tyst publiken är, det är VM och straffläge")
        sleep(2)

        svar = input("Har du vad som krävs för att vinna matchen? (Ja/Nej): ").upper()
        if svar == "JA":
            break
        elif svar == "NEJ":
            print("Du tvekar och publiken suckar. Vi spolar tillbaka tiden.")
            sleep(2)
    print("Då kör vi\n")
    sleep(2)

def skjuta_straff():
    slump = random()
    
    fågel = ("""
((
\\``.
\_`.``-.
( .. ._
 ._-.    `._
   \--.   ,' .
    --._  .  .`.
     --.--- .  .
         .--  ;  .`._
           :-   :   ;. `.__,.,__ __
            \  :       ,-(     ';o>.
              -.:   ,'   ._ .:  (,-,
                 \    ;      ;.  ,:
             ,"-._>-:        ;,'  ---.,---.
             >'"  "-       ,'   "":::::".. `-.
              ;"'_,  (\\ _ :::::::::::'"     ---.
               -(_,' -'),)\.       _      .::::"'  `----._,-"")
                   \_,': .-' -----' --;-.   .   ``.`--.____/
                     -^--'                \(-.  .``-.`-=:-.__)
                                              ..._.-._--.)
                                                 -^---^--.--
""")

    tunnel = ("""
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⢠⣾⣿⣿⣿⣶⣶⣤⣄⠀⠀⠀⠀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⣀⣄⠙⠻⣿⣿⣿⣿⣿⣿⣿⠇⢠⣄⡀⠀⠀⠀⠀⠀
⠀⠀⠀⠀⣴⡄⠀⣤⣶⣿⣿⣿⣿⣦⣄⠙⠻⠿⠿⠿⠏⢠⣿⣿⣿⣄⠀⠀⠀⠀
⠀⠀⠀⣼⣿⡇⢸⣿⣿⣿⣿⣿⣿⣿⣿⠃⠀⠀⠀⠀⠀⠈⢿⣿⣿⣿⣆⠀⠀⠀
⠀⠀⢰⣿⣿⠀⣸⣿⣿⣿⣿⣿⣿⣿⡿⠀⠀⠀⠀⠀⠀⠀⠈⢿⣿⣿⣿⡆⠀⠀
⠀⠀⣿⣿⡿⠀⠻⣿⣿⣿⣿⣿⠿⠛⢁⡀⠀⠀⠀⠀⠀⠀⢀⣄⡙⠻⣿⡗⠀⠀
⠀⠀⠿⠟⠀⠀⠀⠀⠙⠛⢉⣤⣶⣾⣿⣿⣷⣤⡀⠀⣠⣶⣿⣿⣿⣶⡄⠀⠀⠀
⠀⠀⣶⡀⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⡇⠀⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀
⠀⠀⠸⣇⠀⠀⠀⠀⠀⢸⣿⣿⣿⣿⣿⣿⣿⣿⡇⢀⣿⣿⣿⣿⣿⣿⡇⠀⠀⠀
⠀⠀⠀⢻⡆⠀⢀⣀⣀⡈⠻⣿⣿⣿⣿⣿⣿⣿⡇⠸⣿⣿⣿⣿⠿⠋⠁⠀⠀⠀
⠀⠀⠀⠀⠃⠈⣿⣿⣿⣿⣶⣄⠙⠻⢿⠿⠛⠉⠀⠀⠀⠙⠋⣀⣴⠞⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠻⣿⣿⣿⣿⣿⣿⣦⠀⠀⠀⠀⠀⠀⠀⣠⣾⠟⠁⠀⠀⠀⠀⠀
⠀⠀⠀⠀⠀⠀⠀⠀⠉⠛⠻⠛⠛⠋⣀⣀⣀⣠⠤⠀⠈⠉⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀⠀
""")

    sleep(1)
    print("""
+-----------------------------+
ll  1                     2  ll
ll           \ O /           ll
ll             |             ll
ll            / \            ll
ll  3          5          4  ll
+-----------------------------+
""")
    skott = input("Vart vill du skjuta? (1,2,3,4,5): ")

    if skott not in ["1", "2", "3", "4", "5"]:
        print("Ogiltigt val! Du missar chansen.")
        return 0  # ingen poäng

    # Bestäm chans och poäng beroende på skott
    if skott in ["1", "2"]:
        if slump > 0.45:
            return 2
        else:
            if random() > 0.73:
                print("Åh nej!")
                sleep(1)
                print(fågel)
                sleep(1)
                print("En fågel blockerade målet!")
                sleep(1)
            return 0
    elif skott in ["3", "4"]:
        if slump > 0.3:
            return 1
        else:
            return 0
    elif skott == "5":
        if slump > 0.68:
            return 3
        elif random() > 0.8:
            print("Härre gud!")
            sleep(1)
            print(tunnel)
            sleep(1)
            print("Du tunnlade målvakten! Pluss poäng!")
            sleep(1)
            return 6
        else:
            return 0

def spela_match(spelare):

    miss = """
MM      MM  IIIIII    SSSSSS      SSSSSS
MMM    MMM    II    SS     SS   SS     SS
MM M  M MM    II    SS          SS
MM  MM  MM    II      SSSSSS      SSSSSS
MM      MM    II            SS          SS
MM      MM    II    SS     SS   SS     SS
MM      MM  IIIIII    SSSSSS      SSSSSS
"""
    goal = """
  GGGGGG    OOOOOO        AA       LL
GG     GG OO      OO     AAAA      LL
GG       OO        OO   AA  AA     LL
GG   GGG OO        OO  AAAAAAAA    LL
GG     GG  OO     OO  AA     AA    LL
  GGGGGG    OOOOOOO  AA       AA   LLLLLLL
"""

    timer_slut = threading.Event()

    def timer_klart():
        print("\nTiden är ute!")
        timer_slut.set()

    timer = threading.Timer(60, timer_klart)  #sekunder tills matchen är över
    timer.start()

    runda = 1
    while not timer_slut.is_set():
        print(f"\n====== RUNDA {runda} ======")
        runda += 1

        for person in spelare:
            if timer_slut.is_set():
                break

            print(f"\n{person['namn']} från {person['land']} ska skjuta!")
            sleep(1)

            # Kontrollera tid precis innan skottet
            if timer_slut.is_set():
                break

            mål = skjuta_straff()

            if mål > 0:
                print(goal)
                person["poäng"] += mål
            else:
                print(miss)
            sleep(1)

    timer.cancel()

    # Slutresultat sorterat efter poäng
    print("\n===== SLUTRESULTAT =====")
    sleep(1)
    spelare.sort(key=lambda p: p["poäng"], reverse=True)
    for person in spelare:
        print(f"{person['namn']} ({person['land']}): {person['poäng']} poäng")

# Starta spelet
instruktioner()
spelare = skapa_spelare()
lore()
spela_match(spelare)