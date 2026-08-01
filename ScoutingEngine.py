
class ScoutingEngine:


    def __init__(self,df,feature_cols, target):
        self.df = df
        self.target = target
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

    #passing the metric_function it self to parameter -> metric_func
    #passing the raw_file and the standarized_file to parameter ->named_df
    def get_shorlist(self,metric_func,named_df):
         target_row = named_df[named_df['Name'] == self.target] # getting the row of the target
         #converting the row_target (feature cols) into numpy() matrix
         x = target_row[self.feature_cols].to_numpy()[0] 
         # converting the whole file rows (certain feature cols) into numpy matrix
         y = named_df[self.feature_cols].to_numpy() 
         #passing the values of row_target and the rest of the rows to the metric file that conatins the metric functions
         scores = metric_func(x,y)

         #when we changed the target_row and the rest of the raws they were changed to numpy matrix
         #and the numpy matrix only works on numbers and not anything else
         #so we lost the name of the score of each row
         #this step is putting each name next to score in their row 
         results = named_df[['Name']].copy()
         results['scores'] = scores
         return results

        #raw vs standarized top 5 shortlist function
    def get_top_5(self,results_df, ascending=True):
         #execlude the target from the top 5
         filtered = results_df[results_df['Name'] != self.target]
         #sorting results by ascending to get the same score at first 
         #Note : Smaller score -> means Smaller distance -> means more similar to each other
         sorted_results = filtered.sort_values(by='scores', ascending=ascending)
         return sorted_results.head(5)

