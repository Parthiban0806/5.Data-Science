class UnivariateLibrary():

    def quanQual(dataset):
        quan=[]
        qual=[]
        for columnName in dataset.columns:
            #print(columnName)
            if (dataset[columnName].dtype=='O'):
                #print('qual')
                qual.append(columnName)
            else:
                #print('quan')
                quan.append(columnName)
        return quan,qual
        

    def Descriptive_table(dataset,quan):

        descriptive_table=pd.DataFrame(index=["Mean","Median","Mode","Q1:25%","Q2:50%",
                                          "Q3:75%","Q4:100%","IQR","1.5rule","Lesser","Greater","Min","Max"],columns=[quan])
        for columnName in quan:
            descriptive_table.loc["Mean",columnName]=dataset[columnName].mean()
            descriptive_table.loc["Median",columnName]=dataset[columnName].median()
            descriptive_table.loc["Mode",columnName]=dataset[columnName].mode()[0]
            descriptive_table.loc["Q1:25%",columnName]=dataset.describe()[columnName]["25%"]
            descriptive_table.loc["Q2:50%",columnName]=dataset.describe()[columnName]["50%"]
            descriptive_table.loc["Q3:75%",columnName]=dataset.describe()[columnName]["75%"]
            descriptive_table.loc["Q4:100%",columnName]=dataset.describe()[columnName]["max"]
            descriptive_table.loc["IQR",columnName]=descriptive_table.loc["Q3:75%",columnName]-descriptive_table.loc["Q1:25%",columnName]
            descriptive_table.loc["1.5rule",columnName]=1.5*descriptive_table.loc["IQR",columnName]
            descriptive_table.loc["Lesser",columnName]=descriptive_table.loc["Q1:25%",columnName]-descriptive_table.loc["1.5rule",columnName]
            descriptive_table.loc["Greater",columnName]=descriptive_table.loc["Q3:75%",columnName]+descriptive_table.loc["1.5rule",columnName]
            descriptive_table.loc["Min",columnName]=dataset[columnName].min()
            descriptive_table.loc["Max",columnName]=dataset[columnName].max()
            descriptive_table.loc["Skewness",columnName]=dataset[columnName].skew()
            descriptive_table.loc["Kurtosis",columnName]=dataset[columnName].kurtosis()
            descriptive_table.loc["Variance",columnName]=dataset.var()
            descriptive_table.loc["Standard_deviation",columnName]=dataset.std()
            
        return descriptive_table

    
    def Finding_outliers(descriptive_table,quan):

        Lesser=[]
        Greater=[]
    
        for columnName in quan:
            if(descriptive_table.loc["Min"][columnName]<descriptive_table.loc["Lesser"][columnName]):
                Lesser.append(columnName)
            if(descriptive_table.loc["Max"][columnName]>descriptive_table.loc["Greater"][columnName]):
                Greater.append(columnName)
        return Lesser,Greater  


    def replace_outliers(dataset,descriptive_table,quan):

        for columnName in Lesser:
            dataset.loc[dataset[columnName]<descriptive_table.loc["Lesser"][columnName],columnName]=descriptive_table.loc["Lesser"][columnName]
        for columnName in Greater:
            dataset.loc[dataset[columnName]>descriptive_table.loc["Greater"][columnName],columnName]=descriptive_table.loc["Greater"][columnName]
        return dataset


    def freqtable(columnName,dataset):

            freq_table=pd.DataFrame(columns=["unique_value","frequency","relative_requency","cumsum"])
            freq_table["unique_value"]=dataset[columnName].value_counts().index
            freq_table["frequency"]=dataset[columnName].value_counts().values
            freq_table["relative_requency"]=(freq_table["frequency"]/103)
            freq_table["cumsum"]=freq_table["relative_requency"].cumsum()
            return freq_table        
        
            
            
        