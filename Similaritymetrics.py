import numpy as np

class metrics_functions:

    def euclidan_metirc(self,x,y):
        diff = y - x #Numpy minus the target from all the rows each one by one 
        squared = diff**2
        summed = squared.sum(axis = 1)
        return np.sqrt(summed)

    def Manhattan_distance(self,x,y):
        diff = np.abs(y - x)
        # Without the (axis=1) it will some all the players into one players, 
        #but we want summing per player and the (axis=1) do that
        return diff.sum(axis = 1 )  
         
    def Cosine_Similarity(self,x,y):
        numerator = y @ x
        #first part denminator
        x_magnitued = np.sqrt((x**2).sum())
        #Second part denminator
        y_magnitued = np.sqrt((x**2).sum(axis =1))
        denominator = x_magnitued * y_magnitued
        return numerator / denominator
    
    def pearson_correlation(self, x, y):
        x_centered = x - x.mean()
        y_centered = y - y.mean(axis=1, keepdims=True)  # subtract each row's own mean

        numerator = (y_centered * x_centered).sum(axis=1)
        x_denom = np.sqrt((x_centered ** 2).sum())
        y_denom = np.sqrt((y_centered ** 2).sum(axis=1))

        return numerator / (x_denom * y_denom)
        