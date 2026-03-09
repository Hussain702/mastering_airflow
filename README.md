# Apache Airflow Learning & Practice 🚀

This repository contains my hands-on learning and practice with **Apache Airflow**.
It covers the core concepts of workflow orchestration, scheduling, and data pipeline automation using Airflow.

The goal of this repository is to understand how modern **data pipelines are built, scheduled, and monitored** using Airflow.

---

# 📌 What is Apache Airflow?

**Apache Airflow** is an open-source platform used to **programmatically author, schedule, and monitor workflows**.

In Airflow, workflows are written as **Directed Acyclic Graphs (DAGs)** using Python.

Airflow is widely used in **data engineering**, **ETL pipelines**, **machine learning pipelines**, and **data orchestration systems**.

---

# 📚 Topics Covered

This repository covers the following Airflow concepts:

## 1️⃣ Introduction to Airflow

* What is Airflow?
* What Airflow is NOT
* Airflow vs Python Scripts

## 2️⃣ Airflow Fundamentals

* Core Components of Airflow
* Airflow Architecture
* DAGs, Tasks, and Operators

## 3️⃣ Airflow Setup

* Airflow Installation
* Environment Setup
* Airflow UI Overview

## 4️⃣ DAG Development

* Linear DAGs
* DAG Parsing
* DAG Versioning
* Operators and DAG synchronization

## 5️⃣ Airflow Data Communication

* XComs in Airflow
* Manual XComs with kwargs

## 6️⃣ Task Dependencies

* Sequential Tasks
* Parallel Tasks
* Conditional Branching

## 7️⃣ Scheduling in Airflow

* Scheduling Presets
* Cron Syntax
* Delta Triggers

## 8️⃣ Advanced Airflow Concepts

* Incremental Data Loads
* Jinja Templating
* Event-Based Scheduling
* Assets in Airflow
* Inherited DAG Orchestration

---

# ⚙️ Technologies Used

* Python
* Apache Airflow
* Docker (for local setup)
* Jinja Templates

---

# 📂 Project Structure

```
dags/
│
├── linear_dag.py
├── dag_versioning.py
├── xcom_example.py
├── branching_dag.py
├── scheduling_examples.py
├── events_timetable_dag.py
├── assets_example.py
└── incremental_load_dag.py
```

Each DAG demonstrates a specific **Airflow concept or feature**.

---

# 🎯 Learning Objectives

Through this repository I learned:

* How to design **workflow pipelines using DAGs**
* How **task dependencies** work in Airflow
* How to **schedule workflows using cron and event triggers**
* How to pass data between tasks using **XCom**
* How to implement **parallel and conditional workflows**
* How Airflow manages **data pipeline orchestration**

---

# ▶️ Running Airflow Locally

1. Install Airflow

```bash
pip install apache-airflow
```

2. Initialize Airflow

```bash
airflow db init
```

3. Start Airflow services

```bash
airflow webserver
airflow scheduler
```

4. Open Airflow UI

```
http://localhost:8080
```

---

# 📈 Future Improvements

* Add real ETL pipelines
* Integrate with cloud storage (S3 / GCS)
* Add database pipelines (PostgreSQL / MySQL)
* Implement production-grade DAGs

---

# 📬 Connect With Me

If you're interested in **Data Engineering, Airflow, and Data Pipelines**, feel free to connect.

⭐ If you find this repository helpful, consider giving it a star!
