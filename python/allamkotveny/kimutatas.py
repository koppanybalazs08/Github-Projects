import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

bond_periods = pd.read_excel("excel/idoszakok.xlsx")
bond_interest = pd.read_excel("excel/kamat.xlsx")

def compare_by_interest(pair1, pair2):
    fig, axes = plt.subplots(2, 1, sharex = False, figsize = (8,9), gridspec_kw = {"wspace": 0.3, "hspace": 0.45})
    fig.suptitle(f"{pair1} és {pair2} összehasonlítása a kamat alakulása alapján")

    pairs_money = [bond_periods[bond_periods["sorozat"] == pair1].reset_index(drop = True), bond_periods[bond_periods["sorozat"] == pair2].reset_index(drop = True)]

    print(f"{pair1} átlag kamata: {bond_interest.loc[bond_interest["sorozat"] == pair1]["kamat_atlag"].iloc[-1] * 100:.3f}%")
    print(f"{pair2} átlag kamata: {bond_interest.loc[bond_interest["sorozat"] == pair2]["kamat_atlag"].iloc[-1] * 100:.3f}%")


    plts = [None, None]
    for i in range(2):
        plts[i] = sns.lineplot(ax = axes[i], x = pairs_money[i]["idoszak_kezdete"], y = pairs_money[i]["idoszak_kamatozas"])
        plts[i].set_xticks(pairs_money[i]["idoszak_kezdete"])
        plts[i].set_xticklabels(plts[i].get_xticklabels(), rotation = 50)

    axes[0].set_title(pair1)
    axes[1].set_title(pair2)
    plt.margins(x = 0.5, y = 0.5)
    plt.show()

def compare_by_example(pair1, pair2, starting_cash):
    fig, axes = plt.subplots(2, 1, sharex = False, figsize = (8,9), gridspec_kw = {"wspace": 0.3, "hspace": 0.45})
    fig.suptitle(f"{pair1} és {pair2} összehasonlítása egy példa összeg alakulása alapján")

    pairs_money = [bond_periods[bond_periods["sorozat"] == pair1].reset_index(drop = True), bond_periods[bond_periods["sorozat"] == pair2].reset_index(drop = True)]

    plts = [None, None]
    for i in range(2):
        cashflow = {"cash" : []}
        for j in range(len(pairs_money[i])):
            if j == 0:
                cashflow["cash"].append(starting_cash * (1 + pairs_money[i].iloc[0, 2]))
            else:
                cashflow["cash"].append(cashflow["cash"][-1] * (1 + pairs_money[i].iloc[j, 2]))

        cashflow = pd.DataFrame(cashflow).reset_index(drop = True)
        pairs_money[i] =  pairs_money[i].join(cashflow).drop(columns = ["Unnamed: 0"])

        plts[i] = sns.lineplot(ax = axes[i], x = pairs_money[i]["idoszak_kezdete"], y = pairs_money[i]["cash"])
        plts[i].set_xticks(pairs_money[i]["idoszak_kezdete"])
        plts[i].set_xticklabels(plts[i].get_xticklabels(), rotation = 50)

    axes[0].set_title(pair1)
    axes[1].set_title(pair2)
    plt.margins(x = 0.5, y = 0.5)
    plt.show()        

compare_by_example("2031/A", "2032/R1", 100000)
compare_by_interest("2031/A", "2032/R1")