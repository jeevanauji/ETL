# Big Data ETL Pipeline Using PySpark

This project is a simple, production-style **ETL (Extract–Transform–Load) pipeline** built using **PySpark**.  
It demonstrates the complete workflow:

- Load raw CSV data  
- Clean & transform the dataset  
- Perform aggregations  
- Export the final outputs  
- Structuring ETL code into a modular folder system  

This pipeline works **locally on Windows**, without requiring Hadoop or S3.

---

## 🚀 Features

- Modular ETL architecture (`ingestion`, `transformations`, `aggregations`)
- PySpark-based distributed data processing
- Cleaned and aggregated output (CSV format)
- Compatible with Windows, macOS, and Linux
- Zero Hadoop or S3 configuration required

---

## 🗂 Project Structure

ETL/
│── data/
│ └── raw/
│ └── input_data.csv
│
│── etl/
│ ├── ingestion.py
│ ├── transformations.py
│ └── aggregations.py
│
│── outputs/
│ ├── clean_data/
│ └── agg_data/
│
│── main.py
│── requirements.txt
│── README.md

yaml
Copy code

---

## 📦 Dependencies

Install the following before running the project.

### **1. Python**
Required: **Python 3.9 – 3.12**  
(Recommended: Python 3.10 or 3.11)

Download:  
https://www.python.org/downloads/

---

### **2. Java JDK**
Spark needs Java to run.

Required:  
**JDK 11 or JDK 17**

Check Java version:

```sh
java -version
If not installed, download:

JDK 11: https://adoptium.net/

JDK 17: https://adoptium.net/

3. Apache Spark (Embedded via pip)
This project uses PySpark, which automatically installs a Spark runtime.

Install PySpark:

sh
Copy code
pip install pyspark
4. Pandas (for writing output files)
sh
Copy code
pip install pandas
🔧 Installation
Clone the repository:

sh
Copy code
git clone https://github.com/<your-username>/<repo-name>.git
cd <repo-name>
Install dependencies:

sh
Copy code
pip install -r requirements.txt
Example requirements.txt content:

nginx
Copy code
pyspark
pandas
▶️ Running the ETL Pipeline
Place your input CSV here:

bash
Copy code
data/raw/input_data.csv
Then run:

sh
Copy code
python main.py
You should see:

yaml
Copy code
DEBUG: Columns loaded [...]
After transformation: X records
Aggregation completed.
ETL pipeline completed successfully (NO Hadoop).
📤 Output Files
After running the ETL, outputs will be created here:

bash
Copy code
outputs/
   ├── clean_data/clean_output.csv
   └── agg_data/agg_output.csv
⚠️ Windows Notes (IMPORTANT)
PySpark may show warnings such as:

arduino
Copy code
Did not find winutils.exe
HADOOP_HOME is unset
These are harmless because this project does NOT use Hadoop or Parquet writers.

You can ignore them safely.

The ETL will still run correctly.

🧪 Sample Input Format (input_data.csv)
csv
Copy code
id,category,amount,event_time
1,A,100,2024-01-01 10:00:00
2,B,200,2024-02-03 14:30:00
3,A,50,2024-03-05 09:15:00
4,C,300,2024-04-10 11:45:00
🤝 Contributing
Pull requests are welcome.

If you want to contribute:

Fork the repo

Create a new branch

Commit your changes

Open a PR        
