#%%
import sqlite3
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from sqlalchemy import Integer
import csv
from csv import reader



#%%
#Load the csv training file
file_path='C:/Users/ADMIN/Learnpp/Dataset_PP/train.csv' #absolute path
df_training=pd.read_csv(file_path)
#print(df_training.head())

#create connection to sqlite database called Data_base
conn=sqlite3.connect('Data_base')
df_training.to_sql('training_table',conn, if_exists='replace', index=False) #create a table in the database

conn.commit() #commitl
conn.close()

#Load the ideal functions
df_Ideal=pd.read_csv('C:/Users/ADMIN/Learnpp/Dataset_PP/ideal.csv')
#print(Ideal_df.head())

conn=sqlite3.connect('Data_base')
df_Ideal.to_sql('ideal_table',conn, if_exists='replace', index=False) #create a table in the database

conn.commit() #commitl
conn.close()

#Read the test data
#with open('C:/Users/ADMIN/Learnpp/Dataset_PP/test.csv', 'r') as read_obj: #iterate over each row
    #csvreader=reader(read_obj)
    #for row in csvreader:
        #print (row)
        

#find the difference in the y values of the training and ideal functions, and determine the four minimized,
#sum of y deviations squared
#First, connect to the training data'''





connection=sqlite3.connect('Data_base')
t_query=f"SELECT * from training_table" #get training data from table
training_df=pd.read_sql(t_query,connection)
print(training_df.shape)

i_query=f"SELECT * from ideal_table"
ideal_df=pd.read_sql(i_query,connection)
connection.commit()

'''
Create a function least_dev_fx , that takes the following arguemnts:
  train_df
  ideal_df
 Returns a dictionary with four of the most ideal functions.
'''

'''def least_dev_fx(training_df:pd.DataFrame, ideal_df: pd.DataFrame): #indicate that a dataframe type is expected
    #the columns
    t_colum=[f'y{m}' for m in range(1,5)] #training data columns
    i_colum=[f'y{n}' for n in range(1,51)] #ideal data columns
    best_funcs_results={}
    for col_t in t_colum:
        SSD={}
        for col_i in i_colum:
            train_vals=training_df[col_t].values
            ideal_vals=ideal_df[col_i].values

            dev=train_vals-ideal_vals
            #dev=training_df[col_t]-ideal_df[col_i]
            squared_dev=dev**2
            sum_sd=squared_dev.sum()
            SSD[col_i]=sum_sd
        #sort the ideal columns according to their output values
        best_ideal=sorted(SSD.items(), key=lambda item: item[1])[:4] 
        best_funcs_results[col_t]=best_ideal
    return best_funcs_results'''

def least_dev_fx(trainingdata:pd.DataFrame, idealdata: pd.DataFrame): 
    '''identify a function with the least deviation for each value of y column in the training set, compared to 50 ideal functions
    param:trainingdata: data obtained from the database
    param: idealdata:ideal functions data obtained from database
    '''
    best_funcs_results={}
    for col_t in trainingdata.columns:
        SSD={}
        train_vals=trainingdata[col_t].values
        for col_i in idealdata.columns:
            ideal_vals=idealdata[col_i].values
            if len(train_vals)!=len(ideal_vals):
                continue
            dev=train_vals-ideal_vals
            #dev=training_df[col_t]-ideal_df[col_i]
            ssd=(dev**2).sum()
            SSD[col_i]=ssd
        #sort the ideal columns according to their output values
        best_ideal=sorted(SSD.items(), key=lambda item: item[1])[:4] 
        best_funcs_results[col_t]=best_ideal
    return best_funcs_results


results=least_dev_fx(training_df, ideal_df)

            
# %%
