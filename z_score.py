import numpy as np
import pandas as pd

baseline=pd.read_csv("baseline_memory.txt",sep='\t')
spike=pd.read_csv("memory_spike.txt",sep='\t')
variables =baseline[["pss","rss","vmem"]]
print("Baseline shape:", baseline.shape)
print("Variables shape:", variables.shape)
print(variables.describe())

mean = variables.mean()
std = variables.std()

z_score=(spike[["pss","rss","vmem"]]-mean)/std

#To calculate anomalies
threshold=5
anomalies= abs(z_score)>threshold
per=anomalies.any(axis=1)
print("Anomaly %:",per.sum()/len(per)*100)

#To print the detected anomaly
print("\nDetected anomaly rows:\n")
print(spike[per][["wtime", "pss", "rss", "vmem"]])

