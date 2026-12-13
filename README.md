# IS477 Final Project

---

# Contributors

For this project the only member is Jonah Miller (jonaham2). I split off from the rest of my group before Thanksgiving Break--with consent from Prof. Simpson--over concerns due to AI use from the rest of the group. I've had roughly 2 weeks to work on this from essentially scratch. The following is my best attempt at producing as much of a quality project as I could.

I realize that this project is not complete, and I apologize for that. I haven't yet been able to automate a workflow to perform the analysis I will be focusing on nor conducted most of the analysis itself, but this is what I have produced so far.

# Summary

This project is designed to look at different kinds of listening data across platforms ([MusizBrainz](https://musicbrainz.org/doc/MusicBrainz_Database) and [Last.fm](https://www.last.fm/api), specifically) to see how Spotify, collected from [HuggingFace](https://huggingface.co/datasets/maharshipandya/spotify-tracks-dataset), listening data such as energy, tempo, key, etc... relates to the overall song popularity and whether or nor there is an association with the analyzed variables and the genre of music that each song is classified as. I will be querying last.fm and MusicBrainz based off of the HuggingFace data, and cross-referencing them to conduct the above analysis. The research question this project is designed to address is how Spotify audio features predict track popularity. Being able to predict how correlated a certain Spotify audio statistic is to popularity will allow artists to get a rough estimate on how popular a future song they're writing will be with the public, allowing for tuning the parameters of the song to maximize its potential popularity. Additionally, since spotify covers a wide range of music genres, and therefore time periods, I will be able to see--if certain genres correlate to specific eras--how popularity of songs changes over time with the changing genres.

# Data Profile

This project will utilize 3 different datasets:
1. **HuggingFace Base Dataset:** A [csv](Data/dataset.csv) of structured data located in the `Data` directory. Contains 114,000 Spotify tracks across 125 genres, collected with Spotify's Web API and Python. Each row is one track with:
    - Identifiers: “track_id”,” artists”, “album_name”, “track_name”
    - Outcome: “popularity” (0–100, based on total and recent plays)
    - Audio features: “danceability”, “energy”, “key”, “loudness”, “mode”, “speechiness”, “acousticness”, “instrumentalness”, “liveness”, “valence”, “tempo, time_signature”
    - Other fields: “explicit”, “duration_ms”, “track_genre”

This dataset will be used as the base dataset for this project, containing the final result (popularity) as well as the Spotify audio data that is used for predictions. This dataset is licensed under the BSD License Family, which has similar restrictions/permissions as the MIT License: it allows for the use, modification, and redistribution of the data and derivative works as long as the copyright notice, list of conditions, and the warranty disclaimer are preserved (see [LICENSE.md](LICENSE.md))

2. **MusicBrainz Queried Dataset:** A [json](Data/) of semi-structured data queried from the MusicBrainz API. This data contains encyclopedic information on the artists, recordings, releases, and the relationships between them. From this data I hope to obtain:
    - Artist and recording MBIDs: A unique identifier for each track, used to link datasets together.
    - Contextual information like: artist type, country/area, begin/end dates, and first release date.

The core data from MusicBrainz is licensed under a CC0 license, meaning it is in the public domain. This places no restrictions on the use, alteration, and distribution of the original data, allowing me to use it in any manner I desire. However, if I were to use supplmentary data from MusicBrainz, it would be licensed under the CC BY-NC-SA 3.0 license. This license allows for the redistribution and transformation of the data, as long as it properly attributed to the original owner, with alterations listed, distributed non-commercially, and is shared under the same licensing terms. Fortunately, I am not using any supplmental data, and will just be sticking to the core data from MusicBrainz, meaning I will use data solely in the public domain. This data will be used to establish a secondary source of track popularity, as it is crowd-controlled.

As this data file is rather large, it's being stored in the Box application, accessible [here](https://uofi.box.com/s/crek27dcikj16xs99a9ra5x3fhrtu780). For the analysis of this project, the MusicBrainz data file should be stored in [this directory](/Data)

3. **Last.fm Queried Dataset:** A [json](Data/) of semi-structured data queried from the Last.fm API. This data will represent the listening data (similar to MusicBrainz) of listeners on Last.fm, giving me access to similar statistics like artist demographics and listener playcounts for an additional source of popularity. This will include statistics for:
    - Listener count/total play count: Using as a measure of track popularity
    - MBID: Unique identifier for each track that will allow for integration across all 3 datasets

The data acquired from Last.fm is restricted by its [terms of service](https://www.last.fm/api/tos), which dictate the use and distribution of its data. It allows for the alteration and distribution of data for specifically non-commercial uses, and as long as Last.fm is credited and linked to any use of their data.

**IMPORTANT NOTICE:** As of December 1, 2026, Last.fm changed their policy to requiring a subscription to their services to gain access to querying their API. As this change had occurred after the structure of this project was established, and progress had already started, I have to cease using the Last.fm data for the sake of reproducability (and rerunning for the grading).

# Data Quality

The only data quality assessment that I have been able to conduct is an assessment of the HuggingFace data. I've found that, although it's a rather robust dataset, it has some data quality issues that should be addressed. First, the dataset is quite accurate. There was only one column which had any issues with corresponding to a given ground truth, and it was the `first artist` column I created. That column had some minor spelling/semantic errors, representing the same artists with different capitalizations, spacings, and punctuation. This I was easily able to rectify with reconciliation through OpenRefine. I have no complaints about this dataset's column completeness, but question it's population completeness. For the columns, there is only one entire row out of the 114,000 that is missing any data, hinting at a very thourough assembly of the dataset that accurately represents each entry. For the population completeness, though, I wonder how accurately this describes the overall population of music genres. Obviously this dataset can't contain every song from every genre--that would be unfeasible--so it then inherently biases our analysis towards the songs/genres that are included. With respect to timeliness, this dataset is rather lacking. The last time the dataset/metadata was modified was over 3 years ago, and that modification was a minor change to the metadata and not the dataset itself, not taking into account any updated Spotify information on any of the tracks listed. This dataset hasn't been updated since, and can reasonably be assumed that it's out of date with the current Spotify statistics. Finally, I found that this dataset is very consistent with its semantic/syntactic rules. While cleaning the data with OpenRefine, I explored some of the other columns and found that a vast majority of the entries followed the same rules required for each row. Thus, this dataset is very consistent.

# Data Cleaning



# Findings



# Future Work



# Challenges



# Reproducing



# References
