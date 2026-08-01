##Data preprocessing for FIFA dataset
from ScoutingEngine import ScoutingEngine
from Similaritymetrics import metrics_functions
from top_5_comparison import top_similar_5_comaprison_raw_VS_std_for_each_metric
from metrics_comparison import compare_shortlist_across_metrics

import pandas as pd
import numpy as np

df = pd.read_csv('kl.csv', encoding="cp1252")
target_name = "M. Salah"
feature_cols =[
    'Crossing', 'Finishing', 'HeadingAccuracy', 'ShortPassing', 'Volleys',
    'Dribbling', 'Curve', 'FKAccuracy', 'LongPassing', 'BallControl',
    'Acceleration', 'SprintSpeed', 'Agility', 'Reactions', 'Balance',
    'ShotPower', 'Jumping', 'Stamina', 'Strength', 'LongShots',
    'Aggression', 'Interceptions', 'Positioning', 'Vision', 'Penalties',
    'Composure', 'Marking', 'StandingTackle', 'SlidingTackle'
]

engine = ScoutingEngine(df, feature_cols, target_name)
engine.raw_data_file()
engine.standardize_data_file()
metrics = metrics_functions()

top5_std_results = top_similar_5_comaprison_raw_VS_std_for_each_metric(engine,metrics)

compare_shortlist_across_metrics(top5_std_results)



      