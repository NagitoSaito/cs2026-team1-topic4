Puntika:

AI (ChatGPT) is used to write code plotting graph and make a short label for what it did
All code is reviewed and adjusted manually

History of uage can be trace here: https://chatgpt.com/share/6b288a86-359c-83ec-a181-ce1f56428e89

Prompt: 

- Write python code .py file to merge 2 csv table using inner join merge on column "Entity" and "Year" then save the output file

- From csv file with this data structure

<class 'pandas.DataFrame'>
RangeIndex: 2121 entries, 0 to 2120
Data columns (total 7 columns):
 #   Column                           Non-Null Count  Dtype  
---  ------                           --------------  -----  
 0   Entity                           2121 non-null   str    
 1   Code_x                           2121 non-null   str    
 2   Year                             2121 non-null   int64  
 3   GDP per capita                   2121 non-null   float64
 4   World region according to OWID   2051 non-null   str    
 5   Code_y                           2121 non-null   str    
 6   Self-reported life satisfaction  2121 non-null   float64
dtypes: float64(2), int64(1), str(4)
memory usage: 116.1 KB
None

Main task is to explore the effects of COVID-19 (year 2019-2020) toward GDP and Happiness and see if the trend is the same compare to previous (2015-2019) and after (2020-2025)

Write functions that can do as follows: (define functions and put them in same .py file)
1. Plot graph and save image (Graph compare years and happiness):  take data frame as input, plot line chart, x-axis is year (2015-2025), y-axis is life satisfaction score, mark the period from (2019-2020) with red area. Calculate life satisfaction score world wide using average value.
2. Plot graph and save image (Graph compare years and GDP):  take data frame as input, plot line chart, x-axis is year (2015-2025), y-axis is GDP, mark the period from (2019-2020) with red area. Calculate GDP world wide using average value.
3. Same as function 1) but plot several lines each line represent data from one continent
4. Same as function 2) but plot several lines each line represent data from one continent
5. Plot graph and save image (Graph compare GDP and Happiness):  take data frame and year as input, plot scatter plot, x-axis is Happiness, y-axis is GDP. Each point represent each country. Mark country that belong to same continent with same color.

- Write a mark down for psudo function to explain what does the function does and what it take and return. For example:
def plot_world_happiness (dataframe):
plot a graph of {  } and save as png
return None

- write a function to
1. calculate percentage of world GPD fall from 2019 to 2020, take input as a data frame, print the number (for ex. world GDP from 2019 to 2020 fall by x%)
2. repeat 1) but group by continents
3. repeat 1) by use happiness instead of GDP
4. repeat 3) but group by continents

- In function plot_gdp_vs_happiness()
add label below graph showing spearman correlation calculated in that specific year from input


