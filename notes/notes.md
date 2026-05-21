### ideas


#### steps and ideas together so that we are ready to dive deep into it:

 - folder structure
 - look for columns and ask questions like:
    - Billing Amount — can this ever be negative? or null?
    - Date of Admission / Discharge Date — what format might they be in? what if Discharge is before Admission?
    - Age — can someone enter 0? or 999?
    - Gender — could someone type "male", "Male", "MALE", "M" all meaning the same thing?


1. In ideal world, software or OLTP system enforces data entry, but in reality, 
    a. legacy systems exist with no validation
    b. data comes from multiple sources, forms, apis,excel files and third party systems
    c. hospitals especially have old software that dumps rew csvs


    Hospital Software → OLTP Database (raw, operational)
                         ↓
              Data Engineer builds ETL
                         ↓
              Data Warehouse (clean, analytical)
                         ↓
              Data Analyst queries and analyzes



              OLTP Database → query with SQL → extract data → transform → load to warehouse





### DE vs DA in data cleaning:

![alt text](image-1.png)


dirty dataframe → transform() → clean dataframe + error_log


