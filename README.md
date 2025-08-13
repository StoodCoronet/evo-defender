# Project README

## Directory Structure

- **data/**: Contains the test datasets for **TE** and **RAAW**.
- **model/**: Contains the trained **Defender** model.
- **raaw/**: Contains the testing code for **RAAW**.
- **te/**: Contains the testing code for **TE**.
- **raaw/infrastructure/**: Includes the infrastructure code for injecting attacks into **RAAW**.
- **environment.yml**: Specifies the Python environment dependencies required for testing.

## How to Use

### Setting Up the Environment

To create the Python environment, execute the following command:

```bash
conda env create -f environment.yml
```

### Testing for RAAW

1. Navigate to the **raaw** directory:

    ```bash
    cd raaw
    ```

2. Run the test script:

    ```bash
    python run_test.py
    ```

**Expected Output:**

```
===================== Evaluation on Model =====================
Eval with th: Accuracy: 0.8959, Precision: 1.0000, Recall: 0.7542, F1: 0.8599
False Alarms: 0/44, Mis Detects: 6/44, Correct Alarms: 38/44
===================== Evaluation Model fin =====================
```

### Testing for TE

1. Navigate to the **te** directory:

    ```bash
    cd te
    ```

2. Run the test script:

    ```bash
    python run_test.py
    ```

**Expected Output:**

```
===================== Evaluation on Model =====================
Eval with th: Accuracy: 0.9203, Precision: 0.8452, Recall: 0.3636, F1: 0.5084
False Alarms: 7/103, Mis Detects: 14/103, Correct Alarms: 89/103
===================== Evaluation Model fin =====================
```

### Infrastructure for TE  

Use MATLAB 2023b version.  

The folder `infrastructure/attack/attack_pool` contains the attacks to be injected.  

Open the `MultiLoop_mode1.mdl` model file in MATLAB.  

Run `gen_data_from_json.m` script in the MATLAB command window to collect data and inject attacks.  

## Conclusion

Follow the steps above to set up the environment and run the tests for **RAAW** and **TE**. Ensure to check the expected outputs for validation of the results.
```