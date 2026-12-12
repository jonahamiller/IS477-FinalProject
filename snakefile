rule HF_parse:
    input: 
        "Data/dataset.csv", "Data/IS477Project-HF_cleaned.csv"
    output:
        "Data/cleaned_hf.csv"
    script:
        python "Scripts/huggingface_parse.py"