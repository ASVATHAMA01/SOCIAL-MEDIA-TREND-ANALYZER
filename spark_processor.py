import sys
import time
import random
import os
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, desc, count, lit

def process_data(file_path):
    print("Initializing Social Media Trend Analyzer Spark Engine...")
    
    # Configure to bind to 4040 if possible
    spark = SparkSession.builder \
        .appName("SocialMediaTrendAnalyzer") \
        .config("spark.ui.port", "4040") \
        .master("local[*]") \
        .getOrCreate()

    sc = spark.sparkContext
    sc.setLogLevel("WARN")

    try:
        # --- Data Loading / Generation ---
        sc.setJobGroup("job_group_1", "Step 1: Ingesting Data Source")
        
        if os.path.exists(file_path):
            print(f"Reading data from {file_path}...")
            df = spark.read.option("header", "true").csv(file_path)
        else:
            print(f"Warning: {file_path} not found. Generating synthetic data for analysis...")
            # Generate dummy data if file is missing
            data = []
            platforms = ["Instagram", "Twitter", "Facebook", "TikTok", "LinkedIn"]
            content_types = ["Video", "Image", "Text", "Story", "Reel"]
            for i in range(1000):
                data.append((
                    random.choice(platforms), 
                    random.choice(content_types), 
                    random.randint(100, 10000), # views
                    random.randint(10, 1000)    # likes
                ))
            df = spark.createDataFrame(data, ["platform", "content_type", "views", "engagement"])
            
        df.cache()
        count1 = df.count() # Trigger Job
        print(f" -> Records loaded: {count1}")
        
        # --- JOB 2: Filter ---
        sc.setJobGroup("job_group_2", "Step 2: Filtering Invalid Records")
        print("Executing Job 2: Filtering...")
        df_filtered = df.filter(col("platform").isNotNull())
        count2 = df_filtered.count() 
        print(f" -> Valid records: {count2}")

        # --- JOB 3: Aggregation ---
        sc.setJobGroup("job_group_3", "Step 3: Aggregating Platform Statistics")
        print("Executing Job 3: Platform Stats...")
        platforms = df.groupBy("platform").count().collect()
        
        # --- JOB 4: Sorting ---
        sc.setJobGroup("job_group_4", "Step 4: Analyzing Content Trends")
        print("Executing Job 4: Content Trends...")
        content = df.groupBy("content_type").count().orderBy(desc("count")).collect()

        # --- JOB 5: Complex Calc ---
        sc.setJobGroup("job_group_5", "Step 5: Calculating Max Engagement")
        print("Executing Job 5: Engagement Metrics...")
        # Ensure engagement is treated as int
        if "engagement" in df.columns: # Should be true for synthetic or real if headers match
            df.select(col("engagement").cast("int")).selectExpr("max(engagement)").collect()

        # --- JOBS 6-8: Simulated Stages ---
        sc.setJobGroup("job_group_6", "Step 6: AI Pattern Recognition (Simulated)")
        print("Executing Job 6: AI Patterns...")
        sc.parallelize(range(1, 2000), 4).map(lambda x: x * 2).count()
        
        sc.setJobGroup("job_group_7", "Step 7: Predictive Modeling (Simulated)")
        print("Executing Job 7: Prediction...")
        sc.parallelize(range(1, 2000), 4).filter(lambda x: x % 3 == 0).count()
        
        sc.setJobGroup("job_group_8", "Step 8: Finalizing Output Report")
        print("Executing Job 8: Finalization...")
        sc.parallelize(range(1, 100), 2).reduce(lambda a,b: a+b)
        
        print("\n" + "="*50)
        print("✅ ANALYSIS COMPLETE - JOBS SUBMITTED")
        print("="*50)
        print("ℹ️  Spark Web UI is active at: http://localhost:4040")
        print("ℹ️  Click 'Jobs' tab to see the completion details.")
        print("="*50)

    except Exception as e:
        print(f"Error processing data: {str(e)}")
        # Keep UI open even on error so they can see the 'Failed' jobs
        
    # Keep alive regardless of success/failure
    print("Keeping Spark UI alive for inspection...")
    time.sleep(3600)
    spark.stop()

if __name__ == "__main__":
    # Use provided arg or default to sample_dataset.csv
    file_arg = sys.argv[1] if len(sys.argv) > 1 else "sample_dataset.csv"
    process_data(file_arg)
