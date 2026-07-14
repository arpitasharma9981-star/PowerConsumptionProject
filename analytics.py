def hourly_average(data):
    return data.groupby("hour")["load"].mean()
