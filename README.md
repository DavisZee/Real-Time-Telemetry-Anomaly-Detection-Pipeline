# Real-Time-Telemetry-Anomaly-Detection-Pipeline
## Serverless Telemetry & AI Incident Pipeline
 
An event-driven observability pipeline that ingests service request telemetry, detects anomalies in real time with streaming algorithms, stores raw and analytical data in purpose-built stores, and uses an evaluated LLM layer to turn detected incidents into structured, validated summaries.
 
The project is built in vertical slices: a deterministic simulator with known ground truth first, then streaming detectors, then dual-database storage with dbt, then AWS serverless deployment with CI/CD, then a dashboard and LLM evaluation harness. 

## test test
