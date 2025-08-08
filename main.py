from etl.extract import extract_from_csv
from etl.transform import transform
from elt.load import load_to_postgres
def run_etl():
    df_raw  = extract_from_csv('data/orders.csv')
    print("Data Extracted")
    print(df_raw)
    
    #step 2   
    df_clean = transform(df_raw)
    print("data transformed")
    print(df_clean)
if __name__ == "__main__":
    run_etl()