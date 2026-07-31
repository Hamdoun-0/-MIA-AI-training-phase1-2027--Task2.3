
class ScoutingEngine:


    def __init__(self,df,feature_cols, target_name):
        self.df = df
        self.target_name = target_name
        self.feature_cols = feature_cols 

    
    def raw_data_file(self):
           self.raw_features = self.df[self.feature_cols]
           #Dropping rows with missing values
           print("Missing Values:  \n\n",self.raw_features.isnull().sum())
           self.raw_features = self.raw_features.dropna(subset =self.feature_cols)
           print("Dropping Missing Values:  \n\n",self.raw_features.isnull().sum())
           #self.raw_features.index gives you exactly those surviving row labels and not matching similar scores to the wrong names
           #.loc[...] lets you select rows by label instead of by position
           self.raw_features_named = self.df.loc[self.raw_features.index, ['Name'] + self.feature_cols]
           self.raw_features_named.to_csv('raw_feature_file.csv',index=False)

    #Standardizes the features in the DataFrame using z-score normalization.
    def standardize_data_file(self):
        self.standardized_features = (self.raw_features - self.raw_features.mean()) / self.raw_features.std()
        self.standarized_features_named = self.df.loc[self.raw_features.index, ['Name']].join(self.standardized_features)
        self.standarized_features_named.to_csv('Standarized_feature_file.csv',index=False)
