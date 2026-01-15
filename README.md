# Banking Transaction Anomaly Analyzer

## Project Description
This Python project simulates and analyzes a large dataset of banking transactions to identify potential fraudulent or anomalous activity. It is a practical demonstration of applying statistical methods and data analysis techniques to a core problem in the financial sector.

The application uses the Z-score method to flag transactions that are statistical outliers, meaning they fall outside a predefined number of standard deviations from the mean transaction amount. This technique is fundamental in many fraud detection systems.

## Key Features
*   **Data Simulation**: Generates a large, synthetic dataset of 10,000+ transactions for testing.
*   **Statistical Anomaly Detection**: Implements the Z-score method to identify outliers.
*   **Data Processing**: Utilizes the Pandas and NumPy libraries for efficient data manipulation and calculation.
*   **Reporting**: Provides a summary report of the analysis and saves the flagged transactions to a separate CSV file for further investigation.

## Technology Stack
*   **Language**: Python 3.x
*   **Libraries**: `pandas`, `numpy`

## How to Run
1.  **Clone the repository**:
    ```bash
    git clone https://github.com/nourezzatt/banking-anomaly-analyzer.git
    cd banking-anomaly-analyzer
    ```
2.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```
3.  **Run the script**:
    ```bash
    python anomaly_analyzer.py
    ```
    The first run will generate a `transactions.csv` file and then analyze it. Subsequent runs will use the existing CSV file.

## CV Project Description
*Created a Python script to simulate and analyze a large dataset of banking transactions (10,000+ records) to identify potential fraudulent or anomalous activity. Utilized **NumPy** and **Pandas** to apply statistical methods (Z-score) to flag transactions, demonstrating proficiency in data analysis and financial risk mitigation.*
