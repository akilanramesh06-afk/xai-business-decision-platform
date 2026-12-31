import pandas as pd


def calculate_time_index(dates, base_year=2014):
    """
    Convert dates into a continuous monthly time index.

    January 2014 = 0
    February 2014 = 1
    January 2015 = 12
    """
    dates = pd.to_datetime(dates)

    return (dates.dt.year - base_year) * 12 + dates.dt.month - 1