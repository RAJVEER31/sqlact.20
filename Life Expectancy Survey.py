#You are a part of a survey team trying to analyze the life expectancy of different categories. A dataset of Life Expectancy for different countries for the year 2007 is provided to you. Various features may be a responsible factor for different life expectancies.
#use Distribution Charts,Box plot,Violin plot,Density plot,Histogram,Dist Plot

import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
# Load the dataset
data = pd.read_csv('gapminder(2007).csv')
# Display the first few rows of the dataset
print(data.head())
# Distribution of life expectancy
plt.figure(figsize=(10, 6))
sns.histplot(data['life_exp'], kde=True)
plt.title('Distribution of Life Expectancy')
plt.xlabel('Life Expectancy')
plt.ylabel('Frequency') 
plt.show()
# Box plot of life expectancy by continent
plt.figure(figsize=(10, 6))
sns.boxplot(x='continent', y='life_exp', data=data)
plt.title('Box Plot of Life Expectancy by Continent')
plt.xlabel('Continent')
plt.ylabel('Life Expectancy')
plt.show()
# Violin plot of life expectancy by continent
plt.figure(figsize=(10, 6)) 
sns.violinplot(x='continent', y='life_exp', data=data)
plt.title('Violin Plot of Life Expectancy by Continent')
plt.xlabel('Continent')
plt.ylabel('Life Expectancy')
plt.show()
# Density plot of life expectancy
plt.figure(figsize=(10, 6)) 
sns.kdeplot(data['life_exp'], shade=True)
plt.title('Density Plot of Life Expectancy')
plt.xlabel('Life Expectancy')
plt.ylabel('Density')
plt.show()
# Histogram of life expectancy
plt.figure(figsize=(10, 6))
sns.histplot(data['life_exp'], bins=20, kde=False)
plt.title('Histogram of Life Expectancy')
plt.xlabel('Life Expectancy')
plt.ylabel('Frequency')
plt.show()
# Dist plot of life expectancy
plt.figure(figsize=(10, 6))
sns.distplot(data['life_exp'], kde=True)
plt.title('Dist Plot of Life Expectancy')
plt.xlabel('Life Expectancy')
plt.ylabel('Frequency')
plt.show()