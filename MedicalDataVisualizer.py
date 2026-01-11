import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np
#Question 1
df=pd.read_csv("medical_examination.csv")

#Question 2
df["BMI"]=df["weight"]/((df["height"]/100)**2)
df["overweight"]=(df["BMI"]>25).astype(int)
df=df.drop(columns="BMI")
# print(df.head())

#Question 3
df["cholesterol"] = (df["cholesterol"] > 1).astype(int)
df["gluc"] = (df["gluc"] > 1).astype(int)
# print(df.head())

def draw_cat_plot():
    df_cat = df.melt(id_vars = 'cardio', 
                     value_vars = ['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight'], 
                     value_name='value')
    # print(df_cat)

    df_cat = (
        df_cat
            .groupby(['cardio', 'variable', 'value'])
            .size()
            .reset_index(name='total')
    )
    print(df_cat)

    catplot = sns.catplot(data=df_cat, x='variable', y='total', col='cardio', kind='bar', hue='value')

    fig = catplot.fig


    # Do not modify the next two lines
    fig.savefig('catplot.png')
    return fig

draw_cat_plot()
def draw_heat_map():
    df_heat = df[
        (df["ap_lo"] <= df["ap_hi"]) &
        (df["height"] >= df["height"].quantile(0.025)) &
        (df["height"] <= df["height"].quantile(0.975)) &
        (df["weight"] >= df["weight"].quantile(0.025)) &
        (df["weight"] <= df["weight"].quantile(0.975))
    ]
    corr=df_heat.corr()
    mask = np.triu(corr)
    fig, ax = plt.subplots(figsize=(8,6.5))
    sns.heatmap(corr, ax=ax,mask=mask)

    fig.savefig("heatmap.png")
    return fig
draw_heat_map()