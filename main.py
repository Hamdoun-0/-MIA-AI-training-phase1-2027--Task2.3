##Data preprocessing for FIFA dataset
from ScoutingEngine import ScoutingEngine


import pandas as pd
import numpy as np

df = pd.read_csv('kl.csv', encoding="cp1252")
target_name = "Mohamed Salah"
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

        