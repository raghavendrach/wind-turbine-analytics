import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from sqlalchemy import create_engine

engine = create_engine('mysql+pymysql://root:Raghurg%40008@localhost/windturbine_db')

df = pd.read_sql('SELECT * FROM wind_turbine_data', con=engine)

print(df.head())
print(df.info())

plt.figure(figsize=(8, 6))
sns.heatmap(df.corr(), annot=True, cmap='coolwarm')
plt.title('Correlation Heatmap')
plt.savefig('screenshots/correlation_heatmap.png')
plt.show()

plt.figure(figsize=(8, 6))
sns.scatterplot(x=df['Wind_speed'], y=df['Power'])
plt.title('Wind Speed vs Power')
plt.savefig('screenshots/wind_speed_vs_power.png')
plt.show()

sns.countplot(x=df['Failure_status'])
plt.title('Failure Distribution')
plt.savefig("screenshots/failure.png")
plt.show()

