import matplotlib.pyplot as plt
from vizualizalas import vizualizalas as viz

kimutatas_tipus = None

sheet = input("Év: ")

#menü, mainloop
while kimutatas_tipus != "6":

    kimutatas_tipus = input("Kimutatás típusa:\n"
                            "1. Záró - 1\n"
                            "2. Bevétel és Kiadás - 2\n"
                            "3. Bankkártya és Készpénz használat - 3\n"
                            "4. Profit - 4\n"
                            "5. Formázatlan adat kiadása - 5\n"
                            "6. Kilépés - 6\n"
                            ": ")

    if kimutatas_tipus == "1":
        viz.zaro(sheet)
    elif kimutatas_tipus == "2":
        viz.be_ki(sheet)
    elif kimutatas_tipus == "3":
        viz.kp_bk_arany(sheet, input("Hónap ékezetek nélkül (pl: szept, marc): ").strip())
    elif kimutatas_tipus == "4":
        viz.profit(sheet)
    elif kimutatas_tipus == "5":
        viz.write_data(viz.fetch_data(sheet))
    else:
        continue

    if int(kimutatas_tipus) < 5:
        plt.show()
