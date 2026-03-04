# Evaluation-test-gsoc-26

## Monitors Available

For my reference, the following monitors are available:

- **countmon** : Monitor number of processes and threads  
- **cpumon** : Monitor cpu time used  
- **iomon** : Monitor input and output activity  
- **memmon** : Monitor memory usage  
- **nvidiamon** : Monitor NVIDIA GPU activity  
- **wallmon** : Monitor wallclock time  
- **netmon** : Monitor network activity (device level)

---

# Overview

I was assigned with the task of exploring process monitoring and anomaly detection by analyzing time-series data generated with prmon. This git README explains about the process and the outcome of the tasks which I did.

---

# Table of Contents

1. Overview  
2. Features  
3. Installing and familiarizing with prmon  
4. Dataset generation  
5. Anomaly detection  
6. Implementation  
7. Visualization  
8. Evaluation of detection  
9. Suitability  
10. Trade-offs  
11. Results  
12. Reasons for the above results  
13. Repository Structure  
14. Conclusion  
15. AI Usage  

---

# Features

- Process monitoring using prmon  
- Time-series dataset generation  
- Artificial anomaly injection  
- Statistical anomaly detection using z-score  
- Visualisation using prmon_plot.py  

---

# Process of My Assignment

## 1. Installing and familiarizing with prmon

- I cloned prmon using github codespace (I'm predominantly a windows user but I have experience using Ubuntu and Kali and tried using those for this task but i ended up losing more time than necessary for setting up, so I used codespace for now, I will make sure to have my ubuntu or kali ready by the time I start to work on our solution)

- Got to know about the prmon metrics and there are totally **18 columns in the dataset with 16 of them being metrics** including **pss, rss, vmem etc**

### Steps to recreate

```bash
git clone https://github.com/HSF/prmon.git
cd prmon
mkdir build
cd build
```
# Dataset generation

I created two datasets:
1. Baseline dataset
- baseline_memory.txt
2. Anomalous dataset
- memory_spike.txt

In the spike dataset I artificially induced anomalies in pss, rss, vmem after installing stress.

# Anomaly detection
- I generated a very basic anomalous dataset so I used z statistical anomaly detection method and used threshold value as 3.

# Implementation
```python
import numpy as np
import pandas as pd

baseline=pd.read_csv("baseline_memory.txt",sep='\t')
spike=pd.read_csv("memory_spike.txt",sep='\t')
variables =baseline[["pss","rss"]]
print("Baseline shape:", baseline.shape)
print("Variables shape:", variables.shape)
print(variables.describe())

mean = variables.mean()
std = variables.std()

z_score=(spike[["pss","rss"]]-mean)/std

#To calculate anomalies
threshold=3
anomalies= abs(z_score)>threshold
per=anomalies.any(axis=1)
print("Anomaly %:",per.sum()/len(per)*100)

#To print the detected anomaly
print("\nDetected anomaly rows:\n")
print(spike[per][["wtime", "pss", "rss"]])
```
- The baseline dataset is used to compute normal statistics, and the spike dataset is evaluated using the Z-score formula.

# Visualization
I used **prmon_plot.py** to visualise my plots.
```bash
python prmon/package/scripts/prmon_plot.py \
--input memory_spike.txt \
--xvar wtime \
--yvar pss,rss,vmem
```
## Baseline plot
<img width="640" height="480" alt="PrMon_wtime_vs_vmem_pss_rss_baseline" src="https://github.com/user-attachments/assets/7a80525f-3f70-4cdf-8562-ace680d846f0" />

## Memory spike plot
<img width="640" height="480" alt="PrMon_wtime_vs_pss_rss_vmem_memory_spike" src="https://github.com/user-attachments/assets/15f84cf2-a156-462b-b827-0797928161f4" />

# Evaluation of detection
- The anomaly detection method used successfully detected the anomalies in the memory_spike.txt dataset.<br>
- The spike dataset contains values significantly larger than the baseline, therefore the computed z-score exceeds the detection threshold.<br>
- As a result, the spike observations are consistently classified as anomalous relative to the baseline dataset.<br>

# Suitability
- Easy to implement<br>
- Computation is efficient in this context<br>
- Minimal parameter tuning required<br>

# Trade offs
## Feature selection trade off
Initially, the anomaly detection model used three metrics:<br>
     - PSS<br>
     - RSS<br>
     - VMEM<br>
However, VMEM remained nearly constant across the dataset, resulting in unstable Z-score calculations and causing all observations to be flagged as anomalies.
After removing VMEM, the detection results became more stable and the anomaly rate reduced from:<br>
```
100% → 98.36065%
```

# Results

<img width="968" height="680" alt="image" src="https://github.com/user-attachments/assets/6891e03d-5a1e-4bba-a170-5020b16cc4b8" />

<img width="1004" height="684" alt="image" src="https://github.com/user-attachments/assets/69a7139c-4109-40c4-bf09-e5223b94963a" />


<img width="975" height="684" alt="image" src="https://github.com/user-attachments/assets/a4b5389b-776b-4d94-bf02-758bfc84f9f7" />


<img width="1066" height="55" alt="image" src="https://github.com/user-attachments/assets/a26491b9-2b1a-4275-bcb4-096f3498ee7c" />


# Reasons for the above results
- The anomaly detection method identified about 98.3% of the observations as anomalies in the spike dataset.
- This shows that the injected memory workload caused a clear deviation from the normal baseline behaviour.
- A few data points were not flagged as anomalies because their values were still close to the baseline range.
- Overall, the results indicate that the Z-score method was able to effectively detect the injected memory spike.

# Repository structure
evaluation-test-gsoc-26<br>
├── baseline_memory.txt<br>
├── memory_spike.txt<br>
├── z_score.py<br>
├── README.md<br>
├── PrMon_wtime_vs_pss_rss_vmem_memory_spike.png<br>
├──PrMon_wtime_vs_pss_rss_vmem_baseline.png<br>

# Conclusion
- This assignment demonstrated how I used prmon to monitor system resource usage and generate time-series datasets.
- By injecting artificial memory spikes and applying a Z-score anomaly detection method, I successfully monitored and identified abnormal behaviour in the metrics.
- This experiment highlights how I used statistical methods used to detect resource anomalies in monitored workloads.

# AI usage
I used ChatGPT for:
- Getting to know the basics of prmon and related things
- Debugging during implementation
- Structuring my README documentation
