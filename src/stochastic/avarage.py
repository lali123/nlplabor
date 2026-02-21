import pandas as pd

def get_moving_averages(series, window=7):
    return series.rolling(window=window).mean()

# Usage with a dataframe
# df['MA_7'] = get_moving_averages(df['price'])
