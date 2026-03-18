# Electrical Load Analysis – AC Usage Detection

## Overview

This project analyzes electrical current data from a room to identify patterns of appliance usage.
The dataset contains timestamped electrical readings where the **current (in Amperes)** represents the total electricity consumption of the room.

The objective of this project is to:

1. Understand the electrical consumption patterns in the dataset.
2. Identify characteristics that distinguish **Air Conditioner (AC) usage** from other appliances such as lights, fans, and geysers.
3. Propose a logical method to isolate AC consumption from the total current signal.

This analysis is performed using **rule-based signal processing techniques**, not machine learning models.

---

## Dataset Description

The dataset contains one day of electrical measurements recorded at very short intervals.

| Column           | Description                                               |
| ---------------- | --------------------------------------------------------- |
| device_timestamp | Timestamp of the measurement (Unix epoch in milliseconds) |
| voltage          | Supply voltage at the time of measurement                 |
| current          | Total electrical current consumption (Amperes)            |

Example interpretation:

* **Low current values (~0–0.3 A)** represent small devices such as lights and chargers.
* **Medium current values (2–5 A)** represent moderate appliances.
* **High current values (6–12 A or more)** indicate heavy appliances such as air conditioners or geysers.

---

## Project Structure

```
ac_detection_project
│
├── data
│   └── for_assign.xlsx
│
├── src
│   └── src\ac_detection.py
│
├── requirements.txt
├── README.md
└── venv
```

---

## Methodology

The following steps are used to analyze the electrical signal:

### 1. Timestamp Conversion

The dataset stores time as **Unix epoch milliseconds**.
These values are converted into readable datetime format.

### 2. Baseline Load Detection

The **median current value** is used to estimate the baseline electricity usage of the room.

```
Baseline ≈ 0.09 A
```

This represents small devices such as lights and chargers.

### 3. Heavy Load Detection

A threshold is defined to detect high-power appliances:

```
Heavy Load Threshold = Baseline + 6 A
```

Any reading above this threshold indicates a heavy appliance.

### 4. AC Event Identification

Air conditioners typically:

* Draw **6–12 A current**
* Run for **long durations**
* Operate in **compressor cycles**

To identify AC usage:

```
Current > Heavy Load Threshold
AND
Duration > 10 minutes
```

These events are classified as **AC-like events**.

---

## Visualization

The script generates a graph showing:

* **Normal Load (Green)** → Lights / electronics
* **Medium Load (Orange)** → Moderate appliances
* **Heavy Load (Red)** → Possible AC or geyser usage

Long-duration heavy load regions are highlighted to represent **possible AC operation periods**.

---

## How to Run the Project

### 1. Create Virtual Environment

```
python -m venv venv
```

Activate environment:

```
venv\Scripts\Activate
```

### 2. Install Dependencies

```
pip install -r requirements.txt
```

### 3. Run Analysis

```
python src\ac_detection.py
```

---

## Output

The program prints:

* Dataset statistics
* Baseline electricity usage
* Detected heavy appliance events
* Possible AC usage periods

It also generates a visualization showing appliance usage patterns.

---

## Conclusion

The analysis demonstrates that **AC usage can be identified from aggregate electrical current data** by analyzing:

* Current magnitude
* Duration of operation
* Load patterns over time

Using baseline detection and duration filtering, AC operation periods can be separated from other appliances without training a machine learning model.

Keyword included as required: **orion-blue**
