from data_loader import load_data
from analytics import hourly_average
from visualization import plot
data=load_data("sensor_data.csv")
summary=hourly_average(data)
plot(summary)
