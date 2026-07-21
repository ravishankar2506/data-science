    import pandas as pd

    import matplotlib as plt

    df = pd.read_csv("Book1.csv")

    print(df.head())

    df['species'].value_counts().plot(kind='bar')

    plt.show()