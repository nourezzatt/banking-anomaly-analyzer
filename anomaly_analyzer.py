import pandas as pd
import numpy as np
import os

def generate_transaction_data(num_transactions=10000):
    """Generates a synthetic dataset of banking transactions."""
    print("Generating synthetic transaction data...")
    
    # Generate normal transaction amounts (mean 500, std dev 200)
    normal_amounts = np.random.normal(loc=500, scale=200, size=int(num_transactions * 0.98))
    
    # Generate a few large, anomalous transactions (mean 5000, std dev 1000)
    anomaly_amounts = np.random.normal(loc=5000, scale=1000, size=int(num_transactions * 0.02))
    
    # Combine and shuffle
    amounts = np.concatenate([normal_amounts, anomaly_amounts])
    np.random.shuffle(amounts)
    
    # Create dates
    start_date = pd.to_datetime('2025-01-01')
    dates = pd.to_datetime(start_date + pd.to_timedelta(np.random.randint(0, 365, num_transactions), unit='D'))
    
    # Create a DataFrame
    df = pd.DataFrame({
        'TransactionID': range(1, num_transactions + 1),
        'Date': dates,
        'Amount': np.round(amounts, 2),
        'AccountID': np.random.randint(1000, 9999, num_transactions),
        'Category': np.random.choice(['Groceries', 'Salary', 'Rent', 'Investment', 'Transfer', 'Online Purchase'], num_transactions)
    })
    
    return df.sort_values(by='Date').reset_index(drop=True)

def analyze_anomalies(df, threshold_std=2.5):
    """
    Identifies transactions that are statistical outliers (anomalies).
    Uses the Z-score method: transactions outside a certain number of standard deviations
    from the mean are flagged.
    """
    print(f"Analyzing data for anomalies using a {threshold_std} standard deviation threshold...")
    
    # Calculate mean and standard deviation of transaction amounts
    mean_amount = df['Amount'].mean()
    std_amount = df['Amount'].std()
    
    # Calculate Z-score for each transaction
    df['Z_Score'] = (df['Amount'] - mean_amount) / std_amount
    
    # Flag transactions where the absolute Z-score exceeds the threshold
    df['Is_Anomaly'] = np.abs(df['Z_Score']) > threshold_std
    
    # Filter for flagged anomalies
    anomalies = df[df['Is_Anomaly']].sort_values(by='Amount', ascending=False)
    
    return anomalies

def main():
    # 1. Generate or load data
    data_file = 'transactions.csv'
    if os.path.exists(data_file):
        df = pd.read_csv(data_file)
        print(f"Loaded {len(df)} transactions from {data_file}")
    else:
        df = generate_transaction_data(num_transactions=10000)
        df.to_csv(data_file, index=False)
        print(f"Generated and saved {len(df)} transactions to {data_file}")

    # 2. Analyze for anomalies
    anomalies_df = analyze_anomalies(df)
    
    # 3. Report results
    total_anomalies = len(anomalies_df)
    total_transactions = len(df)
    
    print("\n--- Anomaly Analysis Report ---")
    print(f"Total Transactions Analyzed: {total_transactions}")
    print(f"Total Anomalies Flagged: {total_anomalies} ({total_anomalies/total_transactions:.2%})")
    
    if total_anomalies > 0:
        print("\nTop 5 Flagged Anomalies:")
        print(anomalies_df[['Date', 'Amount', 'Category', 'Z_Score']].head())
        
        # Save flagged transactions to a separate file for review
        output_file = 'flagged_anomalies.csv'
        anomalies_df.to_csv(output_file, index=False)
        print(f"\nFull list of anomalies saved to {output_file}")
    else:
        print("No significant anomalies detected.")

if __name__ == "__main__":
    main()
