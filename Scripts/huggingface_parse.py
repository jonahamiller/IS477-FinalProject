huggingface = pd.read_csv('Data/dataset.csv')

with open('Data/dataset.csv', 'rb') as f:
    f_bytes = f.read()

hf_sha = 'b202fa49909b2d5cef71a04b1d21243cfeb36414535f2ca9272aa646721177bd' ## from metadata documentation
sha_256 = hashlib.sha256(f_bytes).hexdigest()
print(sha_256)
print(hf_sha)
print(f"Data hashes match?: {hf_sha == sha_256}") ## ensuring data integrity

print(" ")

nan = np.where(huggingface.isna())
print(f'Column(s) with nan data at {nan}')

print(" ")

duplicates_test = huggingface['track_id'].value_counts()
print(f'There exists {np.sum(duplicates_test >= 2)} duplicate tracks')

print(" ")

hf_cleaned = pd.read_csv('Data/IS477Project-HF_cleaned.csv')
print('HuggingFace dataset was cleaned with OpenRefine, see Data/Openrefine History directory for history file')
hf_cleaned