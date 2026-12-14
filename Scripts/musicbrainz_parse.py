import pandas as pd
import requests
import time
import json

hf_cleaned = pd.read_csv('Data/IS477Project-HF_cleaned.csv')

hf_query = hf_cleaned.groupby('track_genre').sample(n=50)
hf_query = hf_query[['track_id', 'first artist', 'artists', 'track_name']].sort_values(by='first artist')

url = 'http://musicbrainz.org/ws/2/recording'
for row in hf_query.itertuples():
    params = {"fmt":"json", "limit":1000, "query": f"recording:{row[4]} AND artist:{row[2]}"}
    header = {'User-Agent':'ISProject/1.2 (sciencescholar14@gmail.com)'}
    res = requests.get(url, params=params, headers=header)
    if res.status_code == 503:
        continue
    else:
        data = res.json()
    time.sleep(0.5)

    with open('Data/musicbrainz_query.json', 'a') as f:
        f.write(json.dumps(data, indent=3, sort_keys=True))

print('Query complete, data stored in Data/musicbrainz_query.json and in Box')

