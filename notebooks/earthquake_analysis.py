import os
import pandas as pd
import numpy

print("Current Working Directory:")
print(os.getcwd())

df = pd.read_csv(r"C:/Users/user/Desktop/python project/NEW BATCH 2026/Global_Seismic_Trends_Project/raw data/earthquake_raw_full.csv")

print(df.duplicated().sum())

# =====================================================
# DATA CLEANING
# =====================================================

df_clean = df.copy()
columns_to_drop = [ 'magError','depthError','magNst','locationSource','magSource' ]
df_clean.drop(columns=columns_to_drop, inplace=True)

print(df_clean[['nst','dmin','gap','rms']].isnull().sum())

df_clean['nst'] = df_clean['nst'].fillna(df_clean['nst'].median())

df_clean['dmin'] = df_clean['dmin'].fillna(df_clean['dmin'].median())

df_clean['gap'] = df_clean['gap'].fillna(df_clean['gap'].median())

df_clean['rms'] = df_clean['rms'].fillna(df_clean['rms'].median())

print(df_clean[['nst','dmin','gap','rms']].isnull().sum())

print(df_clean['alert'].value_counts(dropna=False))

df_clean['alert'] = df_clean['alert'].fillna('No Alert')

print(df_clean.info())

print(df_clean.isnull().sum())


# =====================================================
# EDA ANALYSIS
# =====================================================

print("MAGNITUDE ANALYSIS")
print(df_clean['mag'].describe())

print("\nDEPTH ANALYSIS")
print(df_clean['depth_km'].describe())

print("\nTSUNAMI ANALYSIS")
print(df_clean['tsunami'].value_counts())

print("\nALERT ANALYSIS")
print(df_clean['alert'].value_counts())

# =====================================================
# EDA VISUALIZATION
# =====================================================

##  -- Magnitude Distribution -- ##

import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(8,5))
plt.hist(df_clean['mag'], bins=20)
plt.title('Earthquake Magnitude Distribution')
plt.xlabel('Magnitude')
plt.ylabel('Frequency')
plt.show()

##---- Magnitude Boxplot---- ##

plt.figure(figsize=(8,5))
sns.boxplot(x=df_clean['mag'])
plt.title('Magnitude Boxplot')
plt.show()

##---- Depth analysis histogram---- ##

plt.figure(figsize=(8,5))
plt.hist(df_clean['depth_km'], bins=30)
plt.title('Earthquake Depth Distribution')
plt.xlabel('Depth (km)')
plt.ylabel('Frequency')
plt.show()


##---- Depth analysis boxplot---- ##
plt.close('all')
plt.figure(figsize=(12,3))
sns.boxplot(x=df_clean['depth_km'])
plt.title('Earthquake Depth Boxplot')
plt.show()

print("DEPTH STATISTICS")
print("Mean:", df_clean['depth_km'].mean())
print("Median:", df_clean['depth_km'].median())
print("Mode:", df_clean['depth_km'].mode()[0])


##=== BIVARIATE ANALYSIS: Magnitude vs Depth ===##

plt.figure(figsize=(8,5))
sns.scatterplot(
    x=df_clean['depth_km'],
    y=df_clean['mag']
)
plt.title('Magnitude vs Depth')
plt.xlabel('Depth (km)')
plt.ylabel('Magnitude')
plt.show()


#Pearson Correlation.#
print("Pearson Correlation between Depth and Magnitude:")
print(df_clean[['depth_km','mag']].corr())

## EDA - Magnitude vs Tsunami  #####
plt.figure(figsize=(8,5))

sns.boxplot(
    x=df_clean['tsunami'],
    y=df_clean['mag']
)
plt.title('Magnitude vs Tsunami')
plt.show()


print(df_clean.groupby('tsunami')['mag'].describe())


# =====================================================
# FEATURE ENGINEERING — DATETIME CONVERSION
# =====================================================

df_clean['time'] = pd.to_datetime(
    df_clean['time'],
    unit='ms'
)
print(df_clean['time'].head())

# Extract Year
df_clean['year'] = df_clean['time'].dt.year

# Extract Month
df_clean['month'] = df_clean['time'].dt.month_name()

# Extract Day Name
df_clean['weekday'] = df_clean['time'].dt.day_name()

# Extract Hour
df_clean['hour'] = df_clean['time'].dt.hour

print(
df_clean[
['time','year','month','weekday','hour']
].head()
)


#Which year recorded the highest number of earthquakes?

print(  df_clean['year'].value_counts() )

# Month Analysis of highest number of earthquakes:?

print( df_clean['month'].value_counts() )

#Requirement Question 3 — Weekday Analysis.

print( df_clean['weekday'].value_counts() )

#Question 4 — Peak Earthquake Hour.

print( df_clean['hour'].value_counts().sort_index() )

# PLACE AND MAGNITUDE ANALYSIS

print(df_clean['place'].sample(20))

# =====================================================
# FEATURE ENGINEERING — LOCATION EXTRACTION
# =====================================================

df_clean['country_region'] = (
    df_clean['place']
    .str.split(',')
    .str[-1]
    .str.strip()
)

print(
df_clean[['place','country_region']].head(20)
)

# =====================================================
# CLEAN LOCATION / COUNTRY COLUMN
# =====================================================

df_clean['country_region'] = (
    df_clean['country_region']
    .str.replace(' region','', regex=False)
    .str.replace('north of ','', regex=False)
    .str.replace('south of ','', regex=False)
    .str.replace('east of ','', regex=False)
    .str.replace('west of ','', regex=False)
    .str.strip()
)

print(
df_clean['country_region'].sample(20)
)

# =====================================================
# STANDARDIZE LOCATION VALUES
# =====================================================

df_clean['country_region'] = (
    df_clean['country_region']

    .replace('CA','California')

    .replace('Alaska','USA')

    .replace('Nevada','USA')

    .replace('U.S. Virgin Islands','Virgin Islands')

)

print( df_clean['country_region'] .value_counts() .head(20))


# =====================================================
# MAGNITUDE CATEGORY CREATION
# =====================================================

def mag_category(mag):

    if mag < 4:
        return 'Minor'

    elif mag < 5:
        return 'Light'

    elif mag < 6:
        return 'Moderate'

    elif mag < 7:
        return 'Strong'

    else:
        return 'Major'


df_clean['mag_category'] = df_clean['mag'].apply(mag_category)

print(
df_clean['mag_category'].value_counts()
)


# =====================================================
# SAVE CLEANED DATASET
# =====================================================

import csv

df_clean.to_csv(
    "mysql_ready_earthquake.csv",
    index=False,
    encoding='utf-8',
    quoting=csv.QUOTE_ALL
)

print("MySQL Ready CSV Created Successfully")

print(df_clean.dtypes)

print(df_clean.columns.tolist())
print(len(df_clean.columns))

with open("mysql_ready_earthquake.csv", "r", encoding="utf-8") as f:
    print(f.readline())














