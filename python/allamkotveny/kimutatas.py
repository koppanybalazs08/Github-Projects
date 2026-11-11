import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

bond_periods = pd.read_excel("excel/idoszakok.xlsx")
bond_interest = pd.read_excel("excel/kamat.xlsx")

def compare_by_interest(pair1, pair2):
    fig, axes = plt.subplots(2, 1, sharex=True, figsize = (8,8))
    fig.suptitle(f"{pair1} és {pair2} összehassonlítása a kamat alakulása alapján")

    sns.lineplot(ax = axes[0], x = bond_periods[bond_periods["sorozat"] == pair1]["idoszak_kezdete"], y = bond_periods[bond_periods["sorozat"] == pair1]["idoszak_kamatozas"])
    plt.show()

compare_by_interest(input("első sorozat: "), input("második sorozat: "))