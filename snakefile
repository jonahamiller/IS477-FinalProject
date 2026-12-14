rule HF_parse:
    input: 
        "Data/dataset.csv", "Data/IS477Project-HF_cleaned.csv"
    output:
        "Data/cleaned_hf.csv"
    script:
        python "Scripts/huggingface_parse.py"

rule MB_parse:
    input:
        "Data/IS477Project-HF_cleaned.csv"
    output:
        "Data/musicbrainz_query.json"
    script:
        python "Scripts/musicbrainz_parse.py"