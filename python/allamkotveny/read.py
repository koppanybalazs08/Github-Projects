import pandas as pd

def open(path):
    base_data = pd.read_excel(path)
    base_data.rename(columns = {"Sorozat" : "sorozat",
                            "Kibocsátás\ndátuma" : "kibocsatas",
                            "Lejárat\ndátuma" : "lejarat",
                            "Kamatfizetés" : "kamatfizetes",
                            "Kamatozási időszak" : "kamatozasi_idoszak",
                            "Kamat\nmértéke" : "kamat",
                            "Féléves\nkamatok" : "kamat_feleves"}, inplace = True)
    
    interest_data = base_data[base_data["sorozat"] != "Sorozat"]
    interest_data.drop(columns = ["kamat_feleves"], inplace = True)

    interest_data.loc[:,["sorozat", "kibocsatas", "lejarat", "kamatfizetes"]] = interest_data.loc[:,["sorozat", "kibocsatas", "lejarat", "kamatfizetes"]].ffill()
    interest_data.dropna(inplace = True)
    interest_data.reset_index(drop = True, inplace = True)

    time_data = pd.DataFrame({"start" : [], "finish" : []})
    for i,period in enumerate(interest_data["kamatozasi_idoszak"]):
        start = period.split(" - ")[0]
        finish = period.split(" - ")[1]
        time_data.loc[i] = [start, finish]

    time_data.reset_index(inplace = True, drop = True)
    time_periods = pd.concat([interest_data.loc[:,["sorozat", "kamat"]], time_data], ignore_index = True, axis = 1)
    time_periods.rename(columns = {0 : "sorozat", 1 : "idoszak_kamatozas" , 2 : "idoszak_kezdete", 3 : "idoszak_vege"}, inplace = True)
    print(time_periods.head())

    interest_data.drop(columns = ["kamatozasi_idoszak", "kamatfizetes", "kamat"], inplace = True)
    interest_data = interest_data.drop_duplicates()

    kamat_mean = []
    for sorozat in interest_data["sorozat"]:
        kamat_mean.append(time_periods.loc[time_periods["sorozat"] == sorozat]["idoszak_kamatozas"].mean())
    interest_data["kamat_atlag"] = kamat_mean
    
    return interest_data, time_periods


bond_interest, bond_periods  = open("excel/allamkotveny.xlsx")
bond_interest.to_excel("excel/kamat.xlsx")
bond_periods.to_excel("excel/idoszakok.xlsx")
