# 🌦️ Real-Time Weather Data Pipeline using AWS Serverless Architecture & Snowflake

A production-style cloud data engineering pipeline that collects weather data from OpenWeather API, processes it using AWS Lambda, stores raw data in Amazon S3 Data Lake, and loads analytics-ready datasets into Snowflake using an event-driven architecture.

![AWS](https://img.shields.io/badge/AWS-Cloud-orange)
![Python](https://img.shields.io/badge/Python-3.x-blue)
![Snowflake](https://img.shields.io/badge/Snowflake-Data%20Warehouse-lightblue)
![Serverless](https://img.shields.io/badge/Architecture-Serverless-green)

---

## 📌 Project Overview

This project implements a **real-time weather data ingestion and analytics pipeline** using a modern **AWS serverless data engineering architecture**.

The pipeline continuously collects weather information from the **OpenWeather API**, processes events using AWS managed services, stores raw and processed data, and finally loads analytical data into **Snowflake Data Warehouse** using **Snowpipe** for near real-time analytics.

The architecture demonstrates a complete end-to-end cloud data pipeline:

**API → Event Processing → NoSQL Storage → Data Lake → Snowflake Analytics**

---

# 🏗️ Architecture


<img src="Docs/Architecture.jpeg" width="900">

OpenWeather API
|
|
v
Amazon EventBridge
|
|
v
AWS Lambda
|
|
v
Amazon DynamoDB
|
|
v
DynamoDB Streams
|
|
v
AWS Lambda
|
|
+----------------+
| |
v v
S3 SQS
| |
| |
v v
External Stage Snowpipe
|
|
v
Snowflake Database


---

# 🔥 Key Features

✅ Real-time weather data ingestion  
✅ Serverless AWS architecture  
✅ Event-driven data processing  
✅ Automated data movement  
✅ DynamoDB stream-based processing  
✅ Cloud data lake implementation  
✅ Snowflake real-time loading  
✅ Scalable and cost-efficient design  
✅ Decoupled architecture using AWS services  

---

# 🛠️ Technology Stack

## Cloud Services

- Amazon EventBridge
- AWS Lambda
- Amazon DynamoDB
- DynamoDB Streams
- Amazon S3
- Amazon SQS
- AWS IAM


## Data Engineering

- ETL Pipeline
- Event-driven architecture
- Data ingestion
- Data transformation
- Data lake design


## Data Warehouse

- Snowflake
- Snowpipe
- External Stage


## API

- OpenWeather API

---

# 📂 Pipeline Components

## 1. Weather Data Source

The pipeline starts by collecting live weather information from OpenWeather API.

Data includes:

- City
- Temperature
- Humidity
- Wind speed
- Weather condition
- Pressure
- Timestamp


Example:

```json
{
 "city": "Kochi",
 "temperature": 30,
 "humidity": 75,
 "condition": "Cloudy",
 "timestamp": "2026-06-26T10:30:00"
}
2. Amazon EventBridge

EventBridge acts as the event scheduler and trigger mechanism.

Responsibilities:

Trigger data collection workflow
Manage event-driven execution
Automate pipeline execution

Flow:

Scheduled Event
        |
        v
Lambda Function
3. AWS Lambda - Data Ingestion

Lambda function fetches weather data from OpenWeather API.

Responsibilities:

Call external API
Validate response
Format JSON
Push data into DynamoDB

Benefits:

Serverless execution
Automatic scaling
No infrastructure management
4. Amazon DynamoDB

DynamoDB stores incoming weather events.

Purpose:

Fast NoSQL storage
Real-time data availability
Event generation source

Example table:

Attribute	Description
city	Location
temperature	Current temperature
humidity	Humidity level
timestamp	Event time
5. DynamoDB Streams

DynamoDB Streams captures every database change.

Whenever new weather data arrives:

New Record
     |
     v
DynamoDB Stream
     |
     v
Lambda Trigger

This enables real-time processing.

6. AWS Lambda Transformation Layer

A second Lambda function processes DynamoDB stream events.

Responsibilities:

Read stream records
Transform data
Prepare analytics format
Send data to storage layer
7. Amazon S3 Data Lake

S3 acts as the raw data storage layer.

Purpose:

Long-term storage
Data lake implementation
Backup
Historical analytics

Data organization:

S3 Bucket

weather-data/

    year=2026/
        month=06/
            day=26/
                weather.json
8. AWS SQS

SQS provides reliable message delivery.

Responsibilities:

Buffer incoming data
Decouple services
Handle failures
Improve reliability

Flow:

Lambda
  |
  v
SQS Queue
  |
  v
Snowpipe
9. Snowpipe

Snowpipe enables continuous loading into Snowflake.

It automatically loads new files from S3.

Features:

Near real-time ingestion
Automated loading
Serverless processing
10. Snowflake Data Warehouse

Snowflake stores processed weather data for analytics.

Used for:

Reporting
Dashboarding
Trend analysis
Business intelligence

Example analytics:

Temperature trends
Weather comparison
Historical analysis
🔄 Complete Data Flow
Weather API

    ↓

EventBridge Scheduler

    ↓

Lambda Extract

    ↓

DynamoDB Storage

    ↓

DynamoDB Stream

    ↓

Lambda Transform

    ↓

S3 Data Lake

    ↓

SQS Queue

    ↓

Snowpipe

    ↓

Snowflake Warehouse

⚙️ Setup Instructions
Clone Repository
git clone https://github.com/AJITHPS7/Weather-Data-Pipeline-Project.git

Navigate:

cd Weather-Data-Pipeline-Project
Configure Environment Variables

Create:

.env

Add:

WEATHER_API_KEY=your_api_key

AWS_REGION=your_region

S3_BUCKET=your_bucket

SNOWFLAKE_ACCOUNT=your_account
Deployment Flow
Create AWS services
Configure IAM permissions
Deploy Lambda functions
Create DynamoDB table
Enable DynamoDB Streams
Configure S3 bucket
Configure Snowpipe
Connect Snowflake stage
📈 Future Enhancements

🔹 Add Apache Airflow orchestration

🔹 Add data quality checks

🔹 Implement AWS Glue catalog

🔹 Add Power BI dashboard

🔹 Add ML weather prediction model

🔹 Containerize using Docker

🎯 Skills Demonstrated
Cloud Data Engineering
AWS Serverless Architecture
ETL Pipeline Development
Real-Time Data Processing
Data Lake Design
Snowflake Integration
Event Driven Architecture
👨‍💻 Author

Ajith P S

MCA Graduate | Data Engineer | AI/ML Enthusiast

GitHub:
https://github.com/AJITHPS7
