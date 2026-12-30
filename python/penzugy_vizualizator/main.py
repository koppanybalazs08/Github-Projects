from pyscript import web, when, display, fs
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

loading_screen = web.page.find(".loading-screen")[0]
loading_screen.style["display"] = "none"

async def connect(func, *args):
    await fs.mount("/project", id = "project")
    img = func(*args)

    display(img, target = "#img", append = False)
    img = web.page.find("img")[0]

    img.style["width"] = "750px"
    img.style["height"] = "750px"
    img.style["display"] = "block"
    img.style["margin-right"] = "auto"
    img.style["margin-left"] = "auto"

    await fs.unmount("/project")


#Adat szerzés és tisztítás 
def fetch_data(sheet):
    table = pd.read_excel("/project/excel/konyveles.xlsx", sheet_name = sheet)
    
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
def write_data(data_table):
    data_table.to_excel("/project/excel/konyveles_pandas_format.xlsx")

#Záró étékek (babakötvény + szumma | készpénz + bankkártya + likvid szumma)
def zaro(sheet):
    data_table = fetch_data(sheet)

    #formázás
    fig, axes = plt.subplots(2, 1, sharex = True, figsize = (8,8))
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

    return fig

#bevétel és kiadás
def be_ki(sheet):
    data_table = fetch_data(sheet)

    fig, axes = plt.subplots(figsize = (8,8))
    plt.title("Kiadások és bevételek(Ft)")

    sns.lineplot(ax = axes, data = data_table["kp_ki"], label = "Készpénz kiadás", color = "limegreen")
    sns.lineplot(ax = axes, data = data_table["kp_be"], label = "Készpénz bevétel", color = "green")

    sns.lineplot(ax = axes, data = data_table["bk_ki"], label = "Bankkártya kiadás", color = "cornflowerblue")
    sns.lineplot(ax = axes, data = data_table["bk_be"], label = "Bankkártya bevétel", color = "blue")

    #formázás
    plt.ylabel("Forint")
    plt.xlabel("Hónap")
    plt.xticks(ticks = list(range(0, len(data_table["szumma"]))), labels = data_table["honapok"], rotation = 30)

    return fig


#bankártya és készpénz használatának aránya (kiadás | bevétel)
def kp_bk_arany(sheet, honap):
    data_table = fetch_data(sheet)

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

    return fig


#Profit
def profit(sheet):
    data_table = fetch_data(sheet)

    #saját szín paletta nyereségesség alapján való színezéshez
    color_palette = []
    for i,value in enumerate(data_table["profit"]):
        if value >= 0:
            color_palette.append("green")
        elif value < 0:
            color_palette.append("red")
    

    fig, axes = plt.subplots(figsize = (8,8))
    plt.title("Havi profit(Ft)")

    #oszlopdiagram
    sns.barplot(ax = axes, x = data_table["honapok"], y = data_table["profit"], palette = color_palette, hue = data_table["honapok"], legend = False)

    #formázás
    plt.ylabel("Forint")
    plt.xlabel("Hónap")
    plt.xticks(ticks = list(range(0, len(data_table["szumma"]))), labels = data_table["honapok"], rotation = 30)

    return fig

@when("click", ".general")
async def start_connect():
    btn = web.page.find(".general")[0]
    if btn.id == "zaro":
        await connect(zaro, "2026")
    elif btn.id == "be-ki":
        await connect(be_ki, "2026")
    elif btn.id == "profit":
        await connect(profit, "2026")
    else:
        honap = web.page.find(".form-select")[0].options.selected.value
        await connect(kp_bk_arany, "2026", honap)