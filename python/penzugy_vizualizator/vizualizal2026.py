import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

#Adat szerzés és tisztítás 
def fetch_data(sheet):
    table = pd.read_excel("excel/konyveles.xlsx", sheet_name = sheet)
    
    #szumma táblázat
    sum_table = table.iloc[[0,2,3,4,5,6],list(range(14, len(table.columns), 14))]
    #iloc[hányadik sor, list(range(hányadik oszloptól,hányadik oszlopig,hány oszloponként))]

    #Összes adat összeállítása
    data_dict = {
            "kotveny":list(table.iloc[15,list(range(4, len(table.columns), 14))])
            ,"kp_be":list(table.iloc[15,list(range(6, len(table.columns), 14))])
            ,"kp_ki":list(table.iloc[15,list(range(8, len(table.columns), 14))])
            ,"bk_be":list(table.iloc[15,list(range(10, len(table.columns), 14))])
            ,"bk_ki":list(table.iloc[15,list(range(12, len(table.columns), 14))])
            ,"kp_záro":list(sum_table.loc[0,:])
            ,"bk_záro":list(sum_table.loc[2,:])
            ,"baba":list(sum_table.loc[3,:])
            ,"szumma":list(sum_table.loc[4,:])
            ,"szumma_likvid":list(sum_table.loc[5,:])
            ,"profit":list(sum_table.loc[6,:])}
    
    data_dict["honapok"] = ['jan','feb','marc', 'apr','maj','jun','jul','aug','szept','okt','nov','dec'][:len(data_dict["szumma"])]

    return pd.DataFrame.from_dict(data_dict)

#data_table exportálása excel fájlba
def write_data():
    data_table.to_excel("excel/konyveles_pandas_format.xlsx")

#Záró étékek (babakötvény + szumma | készpénz + bankkártya + likvid szumma)
def zaro():

    #formázás
    fig, axes = plt.subplots(2, 1, sharex=True, figsize = (8,8))
    fig.suptitle("Záró összegek (Ft)")
    fig.supxlabel("Hónap")

    axes[0].set_ylabel("Millió forint")
    axes[1].set_ylabel("Forint")

    #felső plot
    sns.lineplot(ax = axes[0], data = data_table["baba"].loc[data_table["baba"] > 0], label = "Babakötvény", color = "purple")
    sns.lineplot(ax = axes[0], data = data_table["kotveny"].loc[data_table["kotveny"] > 0] , label = "Kötvény", color = "darkblue")
    sns.lineplot(ax = axes[0], data = data_table["szumma"], label = "Szumma", color = "red")

    #alsó plot
    sns.lineplot(ax = axes[1], data = data_table["szumma_likvid"], label = "Szumma (likvid)", color = "orange")
    sns.lineplot(ax = axes[1], data = data_table["kp_záro"], label = "Készpénz", color = "green")
    sns.lineplot(ax = axes[1], data = data_table["bk_záro"], label = "Bankkártya", color = "blue")

    #x tengely
    plt.xticks(ticks = list(range(0, len(data_table["szumma"]))), labels = data_table["honapok"], rotation = 30)

    plt.savefig(f"kimutatasok/zaro_{sheet}.png")

#bevétel és kiadás
def be_ki():

    plt.figure(figsize = (8,6))
    plt.title("Kiadások és bevételek(Ft)")

    sns.lineplot(data = data_table["kp_ki"], label = "Készpénz kiadás", color = "limegreen")
    sns.lineplot(data = data_table["kp_be"], label = "Készpénz bevétel", color = "green")

    sns.lineplot(data = data_table["bk_ki"], label = "Bankkártya kiadás", color = "cornflowerblue")
    sns.lineplot(data = data_table["bk_be"], label = "Bankkártya bevétel", color = "blue")

    #formázás
    plt.ylabel("Forint")
    plt.xlabel("Hónap")
    plt.xticks(ticks = list(range(0, len(data_table["szumma"]))), labels = data_table["honapok"], rotation = 30)
    plt.savefig(f"kimutatasok/be_ki_{sheet}.png")


#bankártya és készpénz használatának aránya (kiadás | bevétel)
def kp_bk_arany(honap):
    kp_ki = data_table._get_value(data_table.index[data_table["honapok"] == honap][0], "kp_ki")
    bk_ki = data_table._get_value(data_table.index[data_table["honapok"] == honap][0], "bk_ki")
    kp_be = data_table._get_value(data_table.index[data_table["honapok"] == honap][0], "kp_be")
    bk_be = data_table._get_value(data_table.index[data_table["honapok"] == honap][0], "bk_be")

    ki_sum = kp_ki + bk_ki
    be_sum = kp_be + bk_be

    fig, axes = plt.subplots(2, 1, sharex=True, figsize = (8,8))
    fig.suptitle(f"Bankkártya és Készpénz használati aránya ({honap})")

    #kördiagramok
    axes[0].pie([kp_be, bk_be], labels = [f"készpénz bevétel: {kp_be / be_sum * 100 :.2f}%", f"bankkártya bevétel: {bk_be / be_sum * 100 :.2f}%"], colors = ["green", "blue"], explode = [0.1, 0.1], shadow = True)
    axes[1].pie([kp_ki, bk_ki], labels = [f"készpénz kiadás: {kp_ki / ki_sum * 100 :.2f}%", f"bankkártya kiadás: {bk_ki / ki_sum * 100 :.2f}%"], colors = ["limegreen", "cornflowerblue"], explode = [0.1, 0.1], shadow = True)

    plt.savefig(f"kimutatasok/kp_bk_arany_{sheet}_{honap}.png")

#Profit
def profit():

    #saját szín paletta nyereségesség alapján való színezéshez
    color_palette = []
    for i,value in enumerate(data_table["profit"]):
        if value >= 0:
            color_palette.append("green")
        elif value < 0:
            color_palette.append("red")
    

    plt.figure(figsize = (8,6))
    plt.title("Havi profit(Ft)")

    #oszlopdiagram
    sns.barplot(data = data_table["profit"], palette = color_palette)

    #formázás
    plt.ylabel("Forint")
    plt.xlabel("Hónap")
    plt.xticks(ticks = list(range(0, len(data_table["szumma"]))), labels = data_table["honapok"], rotation = 30)
    plt.savefig(f"kimutatasok/profit_{sheet}.png")


kimutatas_tipus = None

sheet = input("Év: ")
data_table = fetch_data(sheet)
"""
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
        zaro()
    elif kimutatas_tipus == "2":
        be_ki()
    elif kimutatas_tipus == "3":
        kp_bk_arany(input("Hónap ékezetek nélkül (pl: szept, marc): ").strip())
    elif kimutatas_tipus == "4":
        profit()
    elif kimutatas_tipus == "5":
        write_data()
    else:
        continue

    if int(kimutatas_tipus) < 5:
        plt.show()
"""