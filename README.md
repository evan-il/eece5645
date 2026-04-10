Distributed Sentiment Analysis on Large-Scale Amazon Reviews

📌 Project Overview

This project implements a high-performance, distributed sentiment analysis pipeline using Apache Spark (PySpark). It is designed to process and classify large-scale textual data (Amazon Product Reviews) by leveraging parallel computing on a high-performance computing (HPC) cluster.

The core objective is to analyze the Strong Scaling performance of Spark's MLlib when transitioning from small-scale testing to massive datasets (16GB+ compressed JSON).

🚀 Key Features

Massive Data Handling: Capable of processing 16GB+ of raw  data, representing millions of user reviews..json.gz

Distributed NLP Pipeline: Full integration of , , and  vectorization.TokenizerStopWordsRemoverTF-IDF

Scalable Machine Learning: Utilizes Spark MLlib's  for high-speed parallel model training.LogisticRegression

Performance Benchmarking: Evaluates execution time, throughput, and speedup across 4, 8, and 16 CPU cores.

🛠️ Tech Stack

Framework: Apache Spark 4.1.0 (PySpark)

Language: Python 3.10+

Platform: Discovery HPC Cluster (Northeastern University)

Libraries: , , pyspark.mlpyspark.sqltime

⚙️ Configuration & Execution

1. Data Source
The pipeline processes the Amazon 2018 Review Dataset. To achieve the "Big Data" target, multiple categories (Books, Electronics, etc.) are combined using wildcard patterns.

Raw Path: /scratch/yang.b2/reviews_*.json.gz

Preprocessing: Removes neutral reviews (Rating = 3) and converts 4-5 stars to Positive (1.0), 1-2 stars to Negative (0.0).

2. Resource Allocation (SLURM)
Due to the memory-intensive nature of JSON parsing and TF-IDF matrix generation, we allocate 120GB RAM to prevent Disk Spilling:

srun --pty --partition courses --nodes 1 --cpus-per-task 16 --mem 120Gb --time 04:00:00 /bin/bash

3. Running the Pipeline
To maximize performance, we explicitly allocate driver and executor memory:

spark-submit \
  --master "local[16]" \
  --driver-memory 100G \
  --executor-memory 100G \
  sentiment_project.py
