import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

bond_periods = pd.read_excel("excel/idoszakok.xlsx")
bond_interest = pd.read_excel("excel/kamat.xlsx")

def compare_by_interest(pair1, pair2):
    fig, axes = plt.subplots(2, 1, sharex = False, figsize = (8,9), gridspec_kw = {"wspace": 0.3, "hspace": 0.45})
    fig.suptitle(f"{pair1} és {pair2} összehasonlítása a kamat alakulása alapján")

    print(f"{pair1} átlag kamata: {bond_interest.loc[bond_interest["sorozat"] == pair1]["kamat_atlag"].iloc[-1] * 100:.3f}%")
    print(f"{pair2} átlag kamata: {bond_interest.loc[bond_interest["sorozat"] == pair2]["kamat_atlag"].iloc[-1] * 100:.3f}%")

    plt1 = sns.lineplot(ax = axes[0], x = bond_periods[bond_periods["sorozat"] == pair1]["idoszak_kezdete"], y = bond_periods[bond_periods["sorozat"] == pair1]["idoszak_kamatozas"])
    plt1.set_xticks(bond_periods[bond_periods["sorozat"] == pair1]["idoszak_kezdete"])
    plt1.set_xticklabels(plt1.get_xticklabels(), rotation = 50)
    axes[0].set_title(pair1)

    plt2 = sns.lineplot(ax = axes[1], x = bond_periods[bond_periods["sorozat"] == pair2]["idoszak_kezdete"], y = bond_periods[bond_periods["sorozat"] == pair2]["idoszak_kamatozas"])
    plt2.set_xticks(bond_periods[bond_periods["sorozat"] == pair2]["idoszak_kezdete"])
    plt2.set_xticklabels(plt2.get_xticklabels(), rotation = 50)
    axes[1].set_title(pair2)

    plt.margins(x = 0.5, y = 0.5)
    plt.show()

def compare_by_example(pair1, pair2, starting_cash):
    fig, axes = plt.subplots(2, 1, sharex = False, figsize = (8,9), gridspec_kw = {"wspace": 0.3, "hspace": 0.45})
    fig.suptitle(f"{pair1} és {pair2} összehasonlítása egy példa összeg alakulása alapján")

    pairs_money = [bond_periods[bond_periods["sorozat"] == pair1], bond_periods[bond_periods["sorozat"] == pair2]]

    for i in range(2):
        cashflow = {"cash" : []}
        for j in range(len(pairs_money[i])):
            if j == 0:
                cashflow["cash"].append(starting_cash)
            else:
                cashflow["cash"].append(cashflow["cash"][-1] * (1 + pairs_money[i].iloc[j, 2]))
        cashflow = pd.DataFrame(cashflow)
        cashflow.reset_index(inplace = True, drop = True)
        pairs_money[i] = pd.concat([pairs_money[i], cashflow], ignore_index = True, axis = 1).reset_index(drop = True).rename(columns = {0:"", 1 : "sorozat", 2 : "idoszak_kamat", 3 : "idoszak_kezdete", 4 : "idoszak_vege", 5 : "kamattal_novelt_penz"})
        pairs_money[i].drop(columns = [""], inplace = True)
        print(pairs_money[i].head())

compare_by_example("2031/A", "2032/R1", 100000)
#compare_by_interest(input("első sorozat: "), input("második sorozat: "))