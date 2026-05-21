import pandas as pd

"""
1. Standardize text columns → uppercase
   (Gender, Blood Type, Medical Condition, 
    Admission Type, Test Results, Medication)

2. Validate dates → correct format, 
   Discharge >= Admission

3. Validate Age → not negative, not above 120

4. Validate Billing Amount → not negative

5. Flag bad rows → don't delete, save to error_log.csv
"""

def transform(df):
    error_log = []

    # we will add steps here one by one

    clean_df = df.copy()
    text_columns = ['Gender','Blood Type','Medical Condition','Admission Type','Test Results','Medication']

    for col in text_columns:
        clean_df[col] = clean_df[col].str.upper().str.strip()
    


    # step2: validate and convert dates
    clean_df['Date of admission']= pd.to_datetime(clean_df['Date of Admission'],errors='coerce')
    clean_df['Discharge Date'] = pd.to_datetime(clean_df['Discharge Date'],errors = 'coerce')

    # flag rows where the data are invalid

    invalid_dates = clean_df[
        clean_df['Date of Admission'].isna() |
        clean_df['Discharge Date'].isna() |
        (clean_df['Discharge Date'] < clean_df['Date of Admission'])
    ]

    error_log.append(invalid_dates)
    clean_df = clean_df.drop(invalid_dates.index)


    # step3 : age validation

    invalid_ages = clean_df[(clean_df['Age'] < 0) | (clean_df['Age'] > 120)]
    error_log.append(invalid_ages)
    clean_df = clean_df.drop(invalid_ages.index)

    



    # step4: billing amount validation

    invalid_billingamt = clean_df[clean_df['Billing Amount']<0]
    error_log.append(invalid_billingamt)
    clean_df = clean_df.drop(invalid_billingamt.index)

    #step 5: save error log

    if error_log:
        error_df = pd.concat(error_log)
        error_df.to_csv('data/error_log.csv', index = False)
        print(f"Error log saved with {len(error_df)} bad rows")

    print(f"Clean data has {len(clean_df)} rows remaning")

    return clean_df, error_log 