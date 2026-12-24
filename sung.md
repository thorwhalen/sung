> built 2026-12-24 08:33 UTC from 6229fdb (main) · sung 0.0.38. Details: build_info.json

# index.html.md

# sung

Music data access: search and process chord sheets and lyrics from the chords&lyrics dataset, and search tracks and build playlists on Spotify.

[pypi](https://pypi.org/project/sung/) · [Documentation](https://thorwhalen.github.io/sung)

# Install

```bash
pip install sung
```

# Agent skill

`sung` ships a `sung-playlist` agent skill (build a Spotify playlist from a list of songs) inside the package, in `sung/data/skills/`. Install it with `gh skill install thorwhalen/sung sung-playlist`, or link it from your `pip install`ed copy: `ln -s "$(python -c 'import sung, pathlib; print(pathlib.Path(sung.__file__).parent / "data/skills/sung-playlist")')" .claude/skills/sung-playlist`.

# Chords and Lyrics Processing

The `sung` package provides powerful tools for processing chord sheets and lyrics, including parsing, filtering, formatting, and rendering to various formats.

## Basic Usage

```python
from sung import render_chords_and_lyrics, search_songs

# Search for songs in the dataset
songs = search_songs(title="wonderwall", artist="oasis")
print(f"Found {len(songs)} songs")

# Get the raw chord sheet text
raw_text = songs.iloc[0]["chords&lyrics"]

# Render to text (reconstruct the original format)
formatted_text = render_chords_and_lyrics(raw_text, to="text")
print(formatted_text)

# Render to PDF
render_chords_and_lyrics(raw_text, to="pdf", output_path="song.pdf")
```

## Advanced Features

### Filter Non-Lyrics Content

Remove extraneous text that isn’t part of the actual song. The keyword is `apply_filter_non_lyrics` – `filter_non_lyrics` is the standalone function it delegates to, and passing *that* name as a keyword is silently ignored:

```python
from sung import remove_non_lyrics

# Remove non-lyrics content (section headers, metadata, etc.)
clean_lyrics = render_chords_and_lyrics(
    raw_text, to="text", apply_filter_non_lyrics=True
)

# Keep metadata lines like [Verse], [Chorus]
clean_with_metadata = render_chords_and_lyrics(
    raw_text, to="text", apply_filter_non_lyrics=True, keep_metadata_lines=True
)

# Standalone function
clean_text = remove_non_lyrics(raw_text)
```

### Pack Lines for Better Space Usage

Combine short lines to make better use of horizontal space:

```python
from sung import pack_song_text

# Pack lines up to 80 characters
packed_text = render_chords_and_lyrics(
    raw_text, to="text", pack_lines=True, max_line_length=80
)

# Standalone function
packed = pack_song_text(raw_text, max_length=80)
```

### Combine Features

Use both filtering and packing together:

```python
# Clean and optimized output
optimized = render_chords_and_lyrics(
    raw_text,
    to="text",
    apply_filter_non_lyrics=True,
    pack_lines=True,
    max_line_length=80,
)
```

## PDF Rendering with Custom Styling

```python
# Custom fonts and spacing
render_chords_and_lyrics(
    raw_text,
    to="pdf",
    output_path="styled_song.pdf",
    page_size="LETTER",  # Can use strings like 'A4', 'LETTER', 'LEGAL'
    lyrics_font={"name": "Times-Roman", "size": 14, "color": "black"},
    chords_font={"name": "Helvetica-Bold", "size": 12, "color": "blue"},
    title_font={"name": "Helvetica-Bold", "size": 18, "color": "darkred"},
    margin=50,
    spacing_chord_lyrics=15,
    spacing_group=20,
)
```

## Dataset Access

The package provides access to a large dataset of songs with chords and lyrics:

```python
from sung import get_lyrics_and_chords_dataset

# Load the full dataset (cached after first load)
df = get_lyrics_and_chords_dataset()
print(f"Dataset contains {len(df)} songs")

# A local copy of the zip is read directly, with no Kaggle credentials:
# pass zip_path=, or set SUNG_CHORDS_AND_LYRICS_ZIP, or keep it where haggle
# downloads it ($HAGGLE_ROOTDIR/zips/eitanbentora/chords-and-lyrics-dataset.zip).
# usecols= loads only the columns you need (the CSV is ~650 MB).
df = get_lyrics_and_chords_dataset(
    usecols=["artist_name", "song_name", "chords&lyrics"]
)

# Search by multiple criteria
results = search_songs(
    title="hotel california", artist="eagles", lyrics="welcome to the hotel"
)
```

## Core Functions

- `render_chords_and_lyrics()`: Main function for rendering chord sheets
- `search_songs()`: Search the song database
- `parse_chord_lyrics()`: Parse raw chord/lyrics text into structured data
- `filter_non_lyrics()`: Remove non-lyrics content
- `pack_song_lines()`: Combine short lines for better formatting
- `extract_title()`: Extract song title from chord sheet
- `get_lyrics_and_chords_dataset()`: Access the full dataset

# Spotify

For spotify tools, you’ll also need spotify API access info:

```default
export SPOTIFY_API_CLIENT_ID="your_api_client_id"
export SPOTIFY_API_CLIENT_SECRET="your_api_client_secrete"
export SPOTIPY_REDIRECT_URI="http://127.0.0.1:8000/callback"
export SPOTIPY_CLIENT_ID="$SPOTIFY_API_CLIENT_ID"
export SPOTIPY_CLIENT_SECRET="$SPOTIFY_API_CLIENT_SECRET"
```

## Spotify API credentials?

To obtain Spotify API credentials, follow these steps:

```none
1.	Create a Spotify Developer Account:

•	Visit the [Spotify Developer Dashboard](https://developer.spotify.com/dashboard/).

•	Log in with your Spotify account or create a new one.

2.	Register a New Application:

•	Click on “Create an App.”

•	Provide an App Name and App Description.

•	Agree to the Developer Terms of Service.

•	Click “Create.”

3.	Retrieve Client ID and Client Secret:

•	After creating the app, you’ll be directed to the app’s dashboard.

•	Here, you’ll find your Client ID and Client Secret.

•	Keep these credentials secure; they are essential for API authentication.

4.	Set Redirect URIs (if applicable):

•	In your app settings, click “Edit Settings.”

•	Under “Redirect URIs,” add the URIs where Spotify should redirect after authentication.

•	This is crucial for certain authorization flows.
```

For detailed information on authorization flows and using your credentials, refer to [Spotify’s Authorization Guide](https://developer.spotify.com/documentation/web-api/concepts/authorization).

Ensure you handle your Client Secret securely and adhere to [Spotify’s Developer Terms of Service](https://developer.spotify.com/terms/).

> **Note on redirect URIs.** Spotify rejects `http://localhost` as
> “Insecure” since April 2025. Use `http://127.0.0.1:PORT/callback` and
> add that exact value (no trailing slash, exact case) in your app
> dashboard’s Redirect URIs.
> **Note on audio features.** Spotify [removed `/audio-features`
> access](https://developer.spotify.com/blog/2024-11-27-changes-to-the-web-api)
> for apps registered after Nov 2024. `sung` degrades gracefully:
> `Tracks.audio_features` returns `{}` with a one-time warning, and
> `Tracks.data` / `Playlist.data` fall back to metadata-only.

# Building a Spotify Playlist from a List of Song Names

Got a list of song names (from a setlist, a chat, a markdown doc) and want a playlist? Use `playlist_from_songs` — it searches Spotify for each song, picks the best match (preferring exact title + artist matches and filtering out covers/karaoke), and creates the playlist in one call.

```python
from sung import playlist_from_songs

songs = [
    ("Clocks", "Coldplay"),
    "Fix You — Coldplay",  # also: "Title - Artist", "Title by Artist"
    {"name": "Believer", "artist": "Imagine Dragons"},
    "Radioactive",  # title only is fine, but match quality drops
]

playlist, matches = playlist_from_songs(
    songs,
    playlist_name="My Mix",
    # public=True,           # default
    # market="US",           # optional ISO market code
    # search_limit=10,       # candidates to consider per song
    # skip_missing=True,     # drop unresolved instead of raising
)

print(playlist.playlist_url)
for m in matches:
    print(m.summary())
    if m.ambiguous:
        for c in m.candidates[:3]:
            print(
                "   alt:",
                c["name"],
                "—",
                ", ".join(c["artists"]),
                "pop=",
                c["popularity"],
            )
```

`matches` is a `list[SongMatch]`. Each match exposes `track_id`, `track_name`, `artist_names`, `album_name`, `popularity`, plus `ambiguous: bool` (top two candidates are different songs/artists scoring within 10 points — worth showing alternatives) and `not_found: bool`.

## CLI

For one-shot use from a file (or stdin), the same logic is wrapped as `python -m sung.playlists`:

```bash
# songs.txt — one song per line; "Title - Artist" or just "Title".
# Comment lines (#), markdown bullets (-, *, 1.), and **bold** are tolerated.
python -m sung.playlists songs.txt --name "My Mix"

# Inspect matches without creating the playlist:
python -m sung.playlists songs.txt --dry-run

# JSON report (for chaining):
python -m sung.playlists songs.txt --name "My Mix" --json

# stdin works too:
cat songs.txt | python -m sung.playlists - --name "My Mix"
```

Other flags: `--private` (default is public), `--market US`.

## Lower-level building blocks

If you want to inspect matches before creating anything (or hand-tune ranking), the helper is a thin layer over:

- `parse_song_descriptor(...)` — turn a descriptor into `(name, artist)`
- `resolve_song(...)` / `resolve_songs(...)` — search + rank, return `SongMatch`(es)
- `Playlist.create_from_track_list(...)` — actually creates the playlist
- `delete_playlist(playlist_id, ask_confirmation=False)` — clean up

A longer worked session (search results as a DataFrame, audio features, audio analysis) is in [misc/docs/spotify_notebook.md](https://github.com/thorwhalen/sung/blob/main/misc/docs/spotify_notebook.md).


# api.html.md

# API reference

| [`sung`](_autosummary/sung.html.md#module-sung)   | Tools to get music metadata (from Spotify, Wikipedia, etc.)   |
|---------------------------------------------------------------------|---------------------------------------------------------------|


# _autosummary/sung.html.md

# sung

Tools to get music metadata (from Spotify, Wikipedia, etc.)

```pycon
>>> from sung.base import Tracks, Playlist  # Import necessary classes
>>> from sung import delete_playlist  # Import delete function for playlists
```

Search for tracks with the query ‘Love’, limiting the results to 7

```pycon
>>> tracks = Tracks.search(query='Love', limit=7)
```

You can also make a `tracks` object by passing a list of track IDs or urls

```pycon
>>> track_ids = [
...     '1vrd6UOGamcKNGnSHJQlSt',
...     '3CeCwYWvdfXbZLXFhBrbnf',
...     '1dGr1c8CrMLDpV6mPbImSI',
...     '0u2P5u6lvoDfwTYjAADbn4',
...     '6nGeLlakfzlBcFdZXteDq7',
...     '6dBUzqjtbnIa1TwYbyw5CM',
...     '7hR22TOX3RorxJPcsz5Wbo'
... ]
>>> tracks = Tracks(track_ids)
```

`tracks` is a `Mapping` (that means “dict-like”), so you can do what you do with dicts…

Like listing the track keys (IDs)

```pycon
>>> list(tracks)
['1vrd6UOGamcKNGnSHJQlSt',
 '3CeCwYWvdfXbZLXFhBrbnf',
 ...,
 '6dBUzqjtbnIa1TwYbyw5CM',
 '7hR22TOX3RorxJPcsz5Wbo']
```

Like accessing the value of a track for a given key.
The value is a bunch of metadata about the track.

```pycon
>>> track_metadata = tracks['1dGr1c8CrMLDpV6mPbImSI']  # get metadata of track via it's id
>>> assert isinstance(track_metadata, dict)
>>> sorted(track_metadata)
['album',
 'artists',
 'available_markets',
 'disc_number',
 'duration_ms',
 'explicit',
 'external_ids',
 'external_urls',
 'href',
 'id',
 'is_local',
 'name',
 'popularity',
 'preview_url',
 'track_number',
 'type',
 'uri']
```

```pycon
>>> df = tracks.data
                                                    name  duration_ms  popularity  ...  track_number   type                                   uri
    id                                                                              ...
    1vrd6UOGamcKNGnSHJQlSt                     Love Story       235266          62  ...             3  track  spotify:track:1vrd6UOGamcKNGnSHJQlSt
    3CeCwYWvdfXbZLXFhBrbnf  Love Story (Taylor’s Version)       235766          76  ...
    ...
    6dBUzqjtbnIa1TwYbyw5CM                    Lovers Rock       213920          85  ...             9  track  spotify:track:6dBUzqjtbnIa1TwYbyw5CM
    7hR22TOX3RorxJPcsz5Wbo                  Love Somebody       204828          86  ...             1  track  spotify:track:7hR22TOX3RorxJPcsz5Wbo
```

Create a new playlist named ‘my_test_playlist’ with the selected tracks

```pycon
>>> playlist = Playlist.create_from_track_list(
...     track_list=list(tracks),
...     playlist_name='my_test_playlist'
... )
```

Get the playlist URL of the newly created playlist (so you can check it out on Spotify)

```pycon
>>> playlist.playlist_url
'https://open.spotify.com/playlist/...'
```

Delete the playlist.

We purposely tried to make deleting a playlist not as easy as the other actions.
So we didn’t attach a delete method to the playlist instance, but put this in a
separate function you have to import.
Also, we made that function verbose, and asking for confirmation by default.
(But there’s arguments to control that, so you can use `functools.partial` to
make your own cowboy (not speaking and not asking for permission) version).

```pycon
>>> delete_playlist(playlist.playlist_id, ask_confirmation=False)
Playlist ... has been deleted (unfollowed).
```

Instantiate a Playlist object using the URL (let’s just use the one we just created!)

```pycon
>>> top50_global_url = 'https://open.spotify.com/playlist/37i9dQZEVXbMDoHDwVN2tF?si=d6e0c7bc8f59473b'
>>> playlist_obj = Playlist(top50_global_url)
>>> df = playlist_obj.data
>>> df['first_artist'] = df['artists'].apply(lambda x: x[0]['name'])
>>> df['name_and_first_artist'] = df['name'] + ' - ' + df['first_artist']
>>> top_5_tracks = playlist_obj.data.iloc[:5].name_and_first_artist
>>> top_5_tracks
id
2plbrEY59IikOBgBGLjaoe          Die With A Smile - Lady Gaga
5vNRhkKd0yEAg8suGBpjeY                           APT. - ROSÉ
6dOtVTDdiauQNBQEDOtlAB    BIRDS OF A FEATHER - Billie Eilish
7ne4VBA60CxGM75vw0EYad        That’s So True - Gracie Abrams
7tI8dRuH2Yc6RuoTjxo4dU                           Who - Jimin
Name: name_and_first_artist, dtype: object
```

### Functions

| [`search_tracks`](_autosummary/sung.html.md#sung.search_tracks)(query[, egress, search_type, ...])   | Search for tracks on Spotify.                                                                    |
|-----------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------|
| [`extract_extra_metadata`](_autosummary/sung.html.md#sung.extract_extra_metadata)(target, \*[, spec])         | Access or construct a value from a given *target* based on the specification declared by *spec*. |
| `df_extract_extra_metadata`(df)                                                                     |                                                                                                  |
| `delete_playlist`(playlist_id[, verbose, ...])                                                      |                                                                                                  |
| `extractor`(spec)                                                                                   |                                                                                                  |
| [`cast_track_key`](_autosummary/sung.html.md#sung.cast_track_key)(track_key[, target_kind, ...])      | Convert a Spotify track key between different formats.                                           |
| [`ensure_track_id`](_autosummary/sung.html.md#sung.ensure_track_id)(track_key, \*[, target_kind, ...]) | Convert a Spotify track key between different formats.                                           |
| [`get_spotify_client`](_autosummary/sung.html.md#sung.get_spotify_client)([client, ensure_scope, ...])    | Get a Spotify client.                                                                            |
| [`ensure_playlist_id`](_autosummary/sung.html.md#sung.ensure_playlist_id)(playlist_spec)                  | Ensure that a playlist ID is in the correct format.                                              |
| [`render_chords_and_lyrics`](_autosummary/sung.html.md#sung.render_chords_and_lyrics)(song[, to, ...])          | Aggregator: render to 'pdf' or 'text'.                                                           |
| [`search_songs`](_autosummary/sung.html.md#sung.search_songs)([title, lyrics, artist, data])        | Search for a song by title, lyrics, or artist.                                                   |
| [`remove_non_lyrics`](_autosummary/sung.html.md#sung.remove_non_lyrics)(song[, keep_metadata])           | Convenience function to filter non-lyrics and return as text.                                    |
| [`pack_song_text`](_autosummary/sung.html.md#sung.pack_song_text)(song[, max_length])                 | Convenience function to pack lines and return as text.                                           |
| [`parse_song_descriptor`](_autosummary/sung.html.md#sung.parse_song_descriptor)(descriptor)                  | Parse a song descriptor into `(name, artist_or_None)`.                                           |
| [`resolve_song`](_autosummary/sung.html.md#sung.resolve_song)(descriptor, \*[, market, ...])        | Resolve one song descriptor to a Spotify track via search + ranking.                             |
| [`resolve_songs`](_autosummary/sung.html.md#sung.resolve_songs)(descriptors, \*[, market, ...])      | Resolve a list of descriptors.                                                                   |
| [`playlist_from_songs`](_autosummary/sung.html.md#sung.playlist_from_songs)(descriptors[, ...])            | Search for each song, then create a playlist with the resolved tracks.                           |

### Classes

| [`Tracks`](_autosummary/sung.html.md#sung.Tracks)(tracks, \*[, client])                  | A collection of Spotify tracks represented by track IDs or track metadata.   |
|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|
| [`PlaylistReader`](_autosummary/sung.html.md#sung.PlaylistReader)(playlist_id, \*[, client])     | Read-only access to a Spotify playlist, given its id, url, uri or href.      |
| [`Playlist`](_autosummary/sung.html.md#sung.Playlist)(playlist_id, \*[, client])           | A Spotify playlist with mutable mapping interface.                           |
| `SpotifyDacc`([client])                                                                        |                                                                              |
| `TracksAnalysis`(playlist)                                                                     |                                                                              |
| [`SongMatch`](_autosummary/sung.html.md#sung.SongMatch)(descriptor, query_name, ...[, ...]) | Result of resolving a single song descriptor.                                |

### *class* sung.Playlist(playlist_id, `*`, client=None)

Bases: [`PlaylistReader`](_autosummary/sung.base.html.md#sung.base.PlaylistReader), [`MutableMapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]]

A Spotify playlist with mutable mapping interface.

#### *classmethod* create_from_track_list(track_list=(), playlist_name='New Playlist', public=True, `*`, client=None, user_id=None)

Create a new playlist from a list of track IDs.

* **Parameters:**
  * **track_list** ([`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – A list of track IDs to add to the playlist.
  * **playlist_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the new playlist.
  * **public** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether the playlist should be public.
  * **client** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any) | [`None`](https://docs.python.org/3/builtins/constants.html#None)) – The Spotify client to use for creating the playlist.
  * **user_id** – The user ID of the playlist owner.
* **Return type:**
  [`Playlist`](_autosummary/sung.base.html.md#sung.base.Playlist)

### *class* sung.PlaylistReader(playlist_id, `*`, client=None)

Bases: [`Tracks`](_autosummary/sung.base.html.md#sung.base.Tracks), [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]]

Read-only access to a Spotify playlist, given its id, url, uri or href.

### *class* sung.SongMatch(descriptor, query_name, query_artist, track_id, track_name, artist_names=list(), album_name=None, popularity=None, score=0.0, candidates=list(), ambiguous=False, not_found=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Result of resolving a single song descriptor.

### *class* sung.Tracks(tracks, `*`, client=None)

Bases: [`TracksBase`](_autosummary/sung.base.html.md#sung.base.TracksBase)

A collection of Spotify tracks represented by track IDs or track metadata.

### sung.cast_track_key(track_key, target_kind='uri', `*`, src_kind=None)

Convert a Spotify track key between different formats.

* **Parameters:**
  * **convert** ( *- track_key - the track key to*)
  * **to** ( *- target_kind - the format to convert*)
  * **key** ( *- src_kind - the format* *of* *the input track*)
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  The track key in the target format.

### Examples

```pycon
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh")
'spotify:track:4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("spotify:track:4iV5W9uYEdYUVa79Axb7Rh", target_kind="id")
'4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh", "url")
'https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key('https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh', "href")
'https://api.spotify.com/v1/tracks/4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh", "uri")
'spotify:track:4iV5W9uYEdYUVa79Axb7Rh'
```

The query string and the language of a link copied from Spotify are dropped:

```pycon
>>> cast_track_key("https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh?si=abc", "id")
'4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("https://open.spotify.com/intl-fr/track/4iV5W9uYEdYUVa79Axb7Rh", "id")
'4iV5W9uYEdYUVa79Axb7Rh'
```

### sung.ensure_playlist_id(playlist_spec)

Ensure that a playlist ID is in the correct format.

* **Parameters:**
  * **id** ( *- playlist_spec - a playlist*)
  * **uri**
  * **href** (*url or*)
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  The playlist ID. The query string (e.g. `?si=...`) and the language
  (e.g. `intl-fr/`) of a link are dropped; a string matching no known format
  is returned as is (assumed to be an id).

### Examples

```pycon
>>> ensure_playlist_id("37i9dQZF1DXcBWIGoYBM5M")
'37i9dQZF1DXcBWIGoYBM5M'
>>> ensure_playlist_id("spotify:playlist:37i9dQZF1DXcBWIGoYBM5M")
'37i9dQZF1DXcBWIGoYBM5M'
>>> ensure_playlist_id("https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M")
'37i9dQZF1DXcBWIGoYBM5M'
>>> ensure_playlist_id("https://api.spotify.com/v1/playlists/37i9dQZF1DXcBWIGoYBM5M")
'37i9dQZF1DXcBWIGoYBM5M'
>>> ensure_playlist_id("https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M?si=abc")
'37i9dQZF1DXcBWIGoYBM5M'
```

### sung.ensure_track_id(track_key, `*`, target_kind='id', src_kind=None)

Convert a Spotify track key between different formats.

* **Parameters:**
  * **convert** ( *- track_key - the track key to*)
  * **to** ( *- target_kind - the format to convert*)
  * **key** ( *- src_kind - the format* *of* *the input track*)
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  The track key in the target format.

### Examples

```pycon
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh")
'spotify:track:4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("spotify:track:4iV5W9uYEdYUVa79Axb7Rh", target_kind="id")
'4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh", "url")
'https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key('https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh', "href")
'https://api.spotify.com/v1/tracks/4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh", "uri")
'spotify:track:4iV5W9uYEdYUVa79Axb7Rh'
```

The query string and the language of a link copied from Spotify are dropped:

```pycon
>>> cast_track_key("https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh?si=abc", "id")
'4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("https://open.spotify.com/intl-fr/track/4iV5W9uYEdYUVa79Axb7Rh", "id")
'4iV5W9uYEdYUVa79Axb7Rh'
```

### sung.extract_extra_metadata(target, `*`, spec={'album_images': Coalesce('album.images', default=None), 'album_name': Coalesce('album.name', default=None), 'album_release_date': Coalesce('album.release_date', default=None), 'album_total_tracks': Coalesce('album.total_tracks', default=None), 'artist_list': Coalesce('artists.\*.name', default=None), 'first_artist': Coalesce('artists.0.name', default=None), 'url': Coalesce('external_urls.spotify', default=None)}, \*\*kwargs)

Access or construct a value from a given *target* based on the
specification declared by *spec*.

Accessing nested data, aka deep-get:

```pycon
>>> target = {'a': {'b': 'c'}}
>>> glom(target, 'a.b')
'c'
```

Here the *spec* was just a string denoting a path,
`'a.b'`. As simple as it should be. You can also use
[`glob`](https://docs.python.org/3/library/glob.html#module-glob)-like wildcard selectors:

```pycon
>>> target = {'a': [{'k': 'v1'}, {'k': 'v2'}]}
>>> glom(target, 'a.*.k')
['v1', 'v2']
```

In addition to `*`, you can also use `**` for recursive access:

```pycon
>>> target = {'a': [{'k': 'v3'}, {'k': 'v4'}], 'k': 'v0'}
>>> glom(target, '**.k')
['v0', 'v3', 'v4']
```

The next example shows how to use nested data to
access many fields at once, and make a new nested structure.

Constructing, or restructuring more-complicated nested data:

```pycon
>>> target = {'a': {'b': 'c', 'd': 'e'}, 'f': 'g', 'h': [0, 1, 2]}
>>> spec = {'a': 'a.b', 'd': 'a.d', 'h': ('h', [lambda x: x * 2])}
>>> output = glom(target, spec)
>>> pprint(output)
{'a': 'c', 'd': 'e', 'h': [0, 2, 4]}
```

`glom` also takes a keyword-argument, *default*. When set,
if a `glom` operation fails with a `GlomError`, the
*default* will be returned, very much like
[`dict.get()`](https://docs.python.org/3/builtins/stdtypes.html#dict.get):

```pycon
>>> glom(target, 'a.xx', default='nada')
'nada'
```

The *skip_exc* keyword argument controls which errors should
be ignored.

```pycon
>>> glom({}, lambda x: 100.0 / len(x), default=0.0, skip_exc=ZeroDivisionError)
0.0
```

* **Parameters:**
  * **target** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – the object on which the glom will operate.
  * **spec** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – Specification of the output object in the form
    of a dict, list, tuple, string, other glom construct, or
    any composition of these.
  * **default** ([*object*](https://docs.python.org/3/builtins/functions.html#object)) – An optional default to return in the case
    an exception, specified by *skip_exc*, is raised.
  * **skip_exc** ([*Exception*](https://docs.python.org/3/builtins/exceptions.html#Exception)) – An optional exception or tuple of
    exceptions to ignore and return *default* (None if
    omitted). If *skip_exc* and *default* are both not set,
    glom raises errors through.
  * **scope** ([*dict*](https://docs.python.org/3/builtins/stdtypes.html#dict)) – Additional data that can be accessed
    via S inside the glom-spec. Read more: scope.

It’s a small API with big functionality, and glom’s power is
only surpassed by its intuitiveness. Give it a whirl!

### sung.get_spotify_client(client=None, `*`, ensure_scope='', scope='', auth=None, requests_session=True, client_credentials_manager=None, oauth_manager=None, auth_manager=None, proxies=None, requests_timeout=5, status_forcelist=None, retries=3, status_retries=3, backoff_factor=0.3, language=None, client_id=None, client_secret=None, redirect_uri=None, state=None, cache_path=None, username=None, show_dialog=False, open_browser=True, cache_handler=None)

Get a Spotify client.

* **Parameters:**
  * **client** ( *- \*\*kwargs - additional arguments to pass to the Spotify*)
  * **auth_manager**
  * **client**
  * **client**

The purpose of having scope and ensure_scope is to allow you to ensure some needed
scopes exist when a code block is asking for a Spotify client with it’s own
scope desires.

### sung.pack_song_text(song, max_length=80)

Convenience function to pack lines and return as text.

* **Parameters:**
  * **song** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Raw text or parsed song data
  * **max_length** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Maximum length for packed lines
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Packed song as text

### sung.parse_song_descriptor(descriptor)

Parse a song descriptor into `(name, artist_or_None)`.

Accepts:

- a plain string: `"Clocks"`
- `"Title - Artist"` or `"Title — Artist"` or `"Title by Artist"`
- a 2-tuple/list `(name, artist)`
- a dict with `name`/`title` and optional `artist`/`artists`

```pycon
>>> parse_song_descriptor("Clocks")
('Clocks', None)
>>> parse_song_descriptor("Clocks - Coldplay")
('Clocks', 'Coldplay')
>>> parse_song_descriptor("Clocks by Coldplay")
('Clocks', 'Coldplay')
>>> parse_song_descriptor("Stand by Me by Ben E. King")
('Stand by Me', 'Ben E. King')
>>> parse_song_descriptor(("Believer", "Imagine Dragons"))
('Believer', 'Imagine Dragons')
>>> parse_song_descriptor({"name": "Fix You", "artist": "Coldplay"})
('Fix You', 'Coldplay')
```

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]

### sung.playlist_from_songs(descriptors, playlist_name='New Playlist', `*`, public=True, market=None, search_limit=10, skip_missing=True, client=None)

Search for each song, then create a playlist with the resolved tracks.

Returns `(playlist, matches)`. `playlist` is `None` if no songs
resolved. `matches` is the list of [`SongMatch`](_autosummary/sung.html.md#sung.SongMatch) results — one
per descriptor — including any that were `not_found` or `ambiguous`.

Use `skip_missing=False` to raise instead of silently dropping
descriptors that could not be resolved.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Playlist`](_autosummary/sung.base.html.md#sung.base.Playlist)], [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`SongMatch`](_autosummary/sung.playlists.html.md#sung.playlists.SongMatch)]]

### sung.remove_non_lyrics(song, keep_metadata=False)

Convenience function to filter non-lyrics and return as text.

* **Parameters:**
  * **song** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Raw text or parsed song data
  * **keep_metadata** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, keep metadata lines (like [Verse])
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Filtered song as text

### sung.render_chords_and_lyrics(song, to='pdf', output_path=None, apply_filter_non_lyrics=False, keep_metadata_lines=False, pack_lines=False, max_line_length=80, \*\*kwargs)

Aggregator: render to ‘pdf’ or ‘text’.

- to=’pdf’: writes file to output_path (required).
- to=’text’: returns reconstructed text.

* **Parameters:**
  * **song** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Raw text or parsed song data
  * **to** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output format (‘pdf’ or ‘text’)
  * **output_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path for PDF output (required for PDF)
  * **apply_filter_non_lyrics** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, filter out non-lyrics content
  * **keep_metadata_lines** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, keep metadata lines (like [Verse]) when filtering
  * **pack_lines** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, pack short lines together for better space usage
  * **max_line_length** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Maximum length for packed lines
  * **\*\*kwargs** – Additional arguments passed to rendering functions
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None) | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### sung.resolve_song(descriptor, `*`, market=None, search_limit=10, ambiguous_score_gap=10.0, client=None)

Resolve one song descriptor to a Spotify track via search + ranking.

Returns a [`SongMatch`](_autosummary/sung.html.md#sung.SongMatch) with the best candidate selected. The match
is flagged `ambiguous` when the top two candidates score within
`ambiguous_score_gap` of each other (callers may want to confirm).

A string such as `"Stand by Me"` can be a title and an artist or a title alone. It
is read as a title and an artist first; when that finds no such song by that artist,
the whole text is searched as a title, and kept if a track has that title.

* **Return type:**
  [`SongMatch`](_autosummary/sung.playlists.html.md#sung.playlists.SongMatch)

### sung.resolve_songs(descriptors, `*`, market=None, search_limit=10, client=None)

Resolve a list of descriptors. See [`resolve_song()`](_autosummary/sung.html.md#sung.resolve_song).

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`SongMatch`](_autosummary/sung.playlists.html.md#sung.playlists.SongMatch)]

### sung.search_songs(title='', `*`, lyrics='', artist='', data=None)

Search for a song by title, lyrics, or artist.

### sung.search_tracks(query, egress=functools.partial(<function glom>, spec='tracks.items', default=None), \*, search_type='track', market=None, year=None, genre=None, limit=20, offset=0, client=<function get_spotify_client>)

Search for tracks on Spotify.

* **Parameters:**
  * **the** ( *- query - the search query* *(**see how to write a query in*) – official documentation)
  * **return.** ( *- offset - the index* *of* *the first item to*)
  * **'from_token'.** ( *- market - An ISO 3166-1 alpha-2 country code* *or* *the string*)
  * **return.**
  * **return.**

### Modules

| [`base`](_autosummary/sung.base.html.md#module-sung.base)                           | Base functionalities for the sung package.                                                |
|--------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| [`chords_and_lyrics`](_autosummary/sung.chords_and_lyrics.html.md#module-sung.chords_and_lyrics) | Tools for chords and lyrics acquisition and processing.                                   |
| [`chords_index`](_autosummary/sung.chords_index.html.md#module-sung.chords_index)           | A SQLite + FTS5 index of the chords-and-lyrics corpus, read without the corpus in memory. |
| [`playlists`](_autosummary/sung.playlists.html.md#module-sung.playlists)                 | Build Spotify playlists from human-friendly song descriptors.                             |
| [`pydantic_models`](_autosummary/sung.pydantic_models.html.md#module-sung.pydantic_models)     | Pydantic models generated by datamodel-codegen using the Spotify API OpenAPI spec.        |
| [`tools`](_autosummary/sung.tools.html.md#module-sung.tools)                         | Tools using sung                                                                          |
| [`util`](_autosummary/sung.util.html.md#module-sung.util)                           | Utility functions for the sung package.                                                   |


# _autosummary/sung.base.html.md

# sung.base

Base functionalities for the sung package.

This module provides foundational tools and abstractions for interacting with Spotify’s
API. It includes classes and functions to search for tracks, manage playlists, and
handle Spotify track metadata. The utilities here are designed to integrate seamlessly
with Spotify’s API and streamline data extraction and manipulation.

Key Components:

- `search_tracks`: A function to perform searches on Spotify, supporting filters such
  as year, genre, and market.
- `TracksBase`: A base class for managing collections of Spotify tracks,
  providing a dictionary-like interface with additional utilities for metadata handling.
- `Tracks`: A concrete implementation of `TracksBase` that uses track IDs or track metadata.
- `PlaylistReader` and `Playlist`: Classes for managing Spotify playlists, offering
  read-only and mutable interfaces respectively.
- Utility functions and constants for managing Spotify clients and data extraction.

This module is foundational for building higher-level operations within the sung package.

### Functions

| `delete_playlist`(playlist_id[, verbose, ...])                                                    |                                                               |
|---------------------------------------------------------------------------------------------------|---------------------------------------------------------------|
| `process_track_columns`(df)                                                                       |                                                               |
| [`search_tracks`](_autosummary/sung.base.html.md#sung.base.search_tracks)(query[, egress, search_type, ...]) | Search for tracks on Spotify.                                 |
| [`track_ids_to_metas`](_autosummary/sung.base.html.md#sung.base.track_ids_to_metas)(track_ids, client)            | Convert track IDs to track metadata using the Spotify client. |
| `track_metadata`(track_id, \*[, client])                                                          |                                                               |
| [`track_metas_to_track_ids`](_autosummary/sung.base.html.md#sung.base.track_metas_to_track_ids)(track_metas)            | Extract track IDs from track metadata.                        |

### Classes

| [`Playlist`](_autosummary/sung.base.html.md#sung.base.Playlist)(playlist_id, \*[, client])       | A Spotify playlist with mutable mapping interface.                         |
|--------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|
| [`PlaylistReader`](_autosummary/sung.base.html.md#sung.base.PlaylistReader)(playlist_id, \*[, client]) | Read-only access to a Spotify playlist, given its id, url, uri or href.    |
| `SpotifyDacc`([client])                                                                    |                                                                            |
| [`Tracks`](_autosummary/sung.base.html.md#sung.base.Tracks)(tracks, \*[, client])              | A collection of Spotify tracks represented by track IDs or track metadata. |
| [`TracksBase`](_autosummary/sung.base.html.md#sung.base.TracksBase)(tracks, \*[, client])          | Base class representing a collection of Spotify tracks.                    |

### *class* sung.base.Playlist(playlist_id, `*`, client=None)

Bases: [`PlaylistReader`](_autosummary/sung.base.html.md#sung.base.PlaylistReader), [`MutableMapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.MutableMapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]]

A Spotify playlist with mutable mapping interface.

#### *classmethod* create_from_track_list(track_list=(), playlist_name='New Playlist', public=True, `*`, client=None, user_id=None)

Create a new playlist from a list of track IDs.

* **Parameters:**
  * **track_list** ([`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]) – A list of track IDs to add to the playlist.
  * **playlist_name** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The name of the new playlist.
  * **public** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether the playlist should be public.
  * **client** ([`Any`](https://docs.python.org/3/library/typing.html#typing.Any) | [`None`](https://docs.python.org/3/builtins/constants.html#None)) – The Spotify client to use for creating the playlist.
  * **user_id** – The user ID of the playlist owner.
* **Return type:**
  [`Playlist`](_autosummary/sung.base.html.md#sung.base.Playlist)

### *class* sung.base.PlaylistReader(playlist_id, `*`, client=None)

Bases: [`Tracks`](_autosummary/sung.base.html.md#sung.base.Tracks), [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]]

Read-only access to a Spotify playlist, given its id, url, uri or href.

### *class* sung.base.Tracks(tracks, `*`, client=None)

Bases: [`TracksBase`](_autosummary/sung.base.html.md#sung.base.TracksBase)

A collection of Spotify tracks represented by track IDs or track metadata.

### *class* sung.base.TracksBase(tracks, `*`, client=None)

Bases: [`Mapping`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any)]]

Base class representing a collection of Spotify tracks.

#### *property* audio_features

Track-level audio features keyed by track id.

Returns `{}` and emits a one-time warning if Spotify rejects the
request (403) — a known restriction for apps registered after the
Nov 2024 Web API deprecation. Callers should treat audio features as
best-effort and fall back to metadata-only paths when empty.

#### dataframe(key=slice(None, None, None), `*`, front_columns=('name', 'artists_names', 'duration_ms', 'popularity', 'explicit', 'album_name', 'album_release_date', 'album_release_year', 'added_at_date', 'url', 'artist_list', 'first_artist', 'first_letter', 'id'), back_columns=('type', 'episode', 'track', 'album', 'disc_number', 'track_number', 'artists', 'preview_url', 'uri', 'href', 'available_markets', 'external_ids', 'external_urls'))

Get tracks metadata for given key(s), as a pandas DataFrame.

By default, will return all tracks in the collection.

* **Return type:**
  `DataFrame`

#### meta_dataframe(key=slice(None, None, None), `*`, front_columns=('name', 'artists_names', 'duration_ms', 'popularity', 'explicit', 'album_name', 'album_release_date', 'album_release_year', 'added_at_date', 'url', 'artist_list', 'first_artist', 'first_letter', 'id'), back_columns=('type', 'episode', 'track', 'album', 'disc_number', 'track_number', 'artists', 'preview_url', 'uri', 'href', 'available_markets', 'external_ids', 'external_urls'))

Get tracks metadata for given key(s), as a pandas DataFrame.

By default, will return all tracks in the collection.

* **Return type:**
  `DataFrame`

### sung.base.search_tracks(query, egress=functools.partial(<function glom>, spec='tracks.items', default=None), \*, search_type='track', market=None, year=None, genre=None, limit=20, offset=0, client=<function get_spotify_client>)

Search for tracks on Spotify.

* **Parameters:**
  * **the** ( *- query - the search query* *(**see how to write a query in*) – official documentation)
  * **return.** ( *- offset - the index* *of* *the first item to*)
  * **'from_token'.** ( *- market - An ISO 3166-1 alpha-2 country code* *or* *the string*)
  * **return.**
  * **return.**

### sung.base.track_ids_to_metas(track_ids, client)

Convert track IDs to track metadata using the Spotify client.

### sung.base.track_metas_to_track_ids(track_metas)

Extract track IDs from track metadata.


# _autosummary/sung.chords_and_lyrics.html.md

# sung.chords_and_lyrics

Tools for chords and lyrics acquisition and processing.

Example usage. The song is inlined rather than read from a file so that the
`to='text'` examples below run as real doctests instead of being skipped:
an example that is never executed is free to drift away from the signature it
claims to demonstrate.

```pycon
>>> raw = '''[Verse 1]
... C       G
... Hello there my friend
... Am      F
... This is a line of lyrics
... '''
>>> print(render_chords_and_lyrics(raw, to='text'))
[Verse 1]
C       G
Hello there my friend
Am      F
This is a line of lyrics
```

The same call with `to='pdf'` writes a file instead of returning text:

```pycon
>>> render_chords_and_lyrics(raw, to='pdf', output_path='out.pdf', lyrics_font={'size':14})
```

New features:

Filter out non-lyrics content. The keyword is `apply_filter_non_lyrics`;
`filter_non_lyrics` is the standalone function it delegates to, and passing
*that* name as a keyword would land in `**kwargs` and be silently ignored.

```pycon
>>> print(render_chords_and_lyrics(raw, to='text', apply_filter_non_lyrics=True))
C       G
Hello there my friend
Am      F
This is a line of lyrics
>>> print(remove_non_lyrics(raw))
C       G
Hello there my friend
Am      F
This is a line of lyrics
```

Keep the section markers (`[Verse 1]` and friends) while filtering:

```pycon
>>> print(render_chords_and_lyrics(
...     raw, to='text', apply_filter_non_lyrics=True, keep_metadata_lines=True
... ))
[Verse 1]
C       G
Hello there my friend
Am      F
This is a line of lyrics
```

Pack lines for better space usage (not sure this works as intended):

```pycon
>>> packed_txt = render_chords_and_lyrics(raw, to='text', pack_lines=True, max_line_length=80)
>>> packed_txt = pack_song_text(raw, max_length=80)
```

Combine both features:

```pycon
>>> optimized = render_chords_and_lyrics(raw, to='text', apply_filter_non_lyrics=True, pack_lines=True)
```

### Functions

| `complete_font_spec`(spec, default)                                                                 |                                                                                        |
|-----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------|
| [`ensure_parsed_song`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.ensure_parsed_song)(song)                           | If song is a string, parse it and return (list_of_sections, raw_text).                 |
| `extract_title`(raw_text)                                                                           |                                                                                        |
| [`filter_non_lyrics`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.filter_non_lyrics)(song[, keep_metadata_lines])     | Filter out non-lyrics content from a song.                                             |
| `get_color`(col_str)                                                                                |                                                                                        |
| [`get_lyrics_and_chords_dataset`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.get_lyrics_and_chords_dataset)(\*[, zip_path, ...]) | Load the Kaggle chords-and-lyrics corpus (~135K songs) as a DataFrame.                 |
| `is_chord_line`(line)                                                                               |                                                                                        |
| [`is_likely_lyrics`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.is_likely_lyrics)(line[, has_chords_before])        | Determine if a line is likely to contain lyrics.                                       |
| [`pack_song_lines`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.pack_song_lines)(song[, max_line_length, ...])      | Pack multiple short lines together to make better use of horizontal space.             |
| [`pack_song_text`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.pack_song_text)(song[, max_length])                 | Convenience function to pack lines and return as text.                                 |
| [`parse_chord_lyrics`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.parse_chord_lyrics)(raw_text)                       | Generator: parse fixed-width chords/lyrics and yield dicts with 'chords' and 'lyrics'. |
| [`remove_non_lyrics`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.remove_non_lyrics)(song[, keep_metadata])           | Convenience function to filter non-lyrics and return as text.                          |
| [`render_chords_and_lyrics`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.render_chords_and_lyrics)(song[, to, ...])          | Aggregator: render to 'pdf' or 'text'.                                                 |
| [`render_chords_and_lyrics_to_pdf`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.render_chords_and_lyrics_to_pdf)(song, \*, ...)     | Render song to PDF with styling parameters.                                            |
| [`render_chords_and_lyrics_to_text`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.render_chords_and_lyrics_to_text)(song)             | Reconstruct fixed-width text from parsed song data.                                    |
| [`resolve_page_size`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.resolve_page_size)(page_size)                       | Resolve page size from string or return the object as-is.                              |
| [`search_songs`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.search_songs)([title, lyrics, artist, data])        | Search for a song by title, lyrics, or artist.                                         |

### Classes

| [`FontSpec`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.FontSpec)(\*, name, size, color, alpha)   |    |
|-------------------------------------------------------------------------------------------|----|

### *class* sung.chords_and_lyrics.FontSpec(`*`, name, size, color, alpha)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### sung.chords_and_lyrics.ensure_parsed_song(song)

If song is a string, parse it and return (list_of_sections, raw_text).
If song is already iterable of dicts, return (list(song), None).

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)], [`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`None`](https://docs.python.org/3/builtins/constants.html#None)]

### sung.chords_and_lyrics.filter_non_lyrics(song, keep_metadata_lines=False)

Filter out non-lyrics content from a song.

* **Parameters:**
  * **song** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Raw text or parsed song data
  * **keep_metadata_lines** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, keep lines that start with [ (like [Verse])
* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]
* **Returns:**
  Filtered list of song sections

### sung.chords_and_lyrics.get_lyrics_and_chords_dataset(`*`, zip_path=None, usecols=None)

Load the Kaggle chords-and-lyrics corpus (~135K songs) as a DataFrame.

A local zip is read directly, with no Kaggle credentials: `zip_path` if
given, else `local_chords_and_lyrics_zip()`. Only when there is no local
copy is the dataset downloaded through `haggle` (which needs credentials).

* **Parameters:**
  * **zip_path** – Path to the dataset zip (as downloaded from Kaggle).
  * **usecols** – Columns to load. The CSV is ~650 MB; loading only the columns
    you need roughly halves the time and memory.

### sung.chords_and_lyrics.is_likely_lyrics(line, has_chords_before=False)

Determine if a line is likely to contain lyrics.

* **Parameters:**
  * **line** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – The line to check
  * **has_chords_before** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Whether the previous line contained chords
* **Return type:**
  [`bool`](https://docs.python.org/3/builtins/functions.html#bool)
* **Returns:**
  True if the line is likely lyrics, False otherwise

### sung.chords_and_lyrics.pack_song_lines(song, max_line_length=80, preserve_chord_alignment=True)

Pack multiple short lines together to make better use of horizontal space.

* **Parameters:**
  * **song** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Raw text or parsed song data
  * **max_line_length** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Maximum length of packed lines
  * **preserve_chord_alignment** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – Reserved. Chord alignment is column-based, so
    sections that carry chords are always kept as they are and never
    merged with their neighbours; only chordless lyric lines are packed.
* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]
* **Returns:**
  List of song sections with packed lines. Blank lines and `[Section]`
  headers always start a new packed line.

```pycon
>>> [s["lyrics"] for s in pack_song_lines("aa bb\n\ncc", max_line_length=80)]
['aa bb', '', 'cc']
```

### sung.chords_and_lyrics.pack_song_text(song, max_length=80)

Convenience function to pack lines and return as text.

* **Parameters:**
  * **song** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Raw text or parsed song data
  * **max_length** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Maximum length for packed lines
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Packed song as text

### sung.chords_and_lyrics.parse_chord_lyrics(raw_text)

Generator: parse fixed-width chords/lyrics and yield dicts with ‘chords’ and ‘lyrics’.
Each ‘chords’ is List of (chord_name, start_index).

### sung.chords_and_lyrics.remove_non_lyrics(song, keep_metadata=False)

Convenience function to filter non-lyrics and return as text.

* **Parameters:**
  * **song** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Raw text or parsed song data
  * **keep_metadata** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, keep metadata lines (like [Verse])
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  Filtered song as text

### sung.chords_and_lyrics.render_chords_and_lyrics(song, to='pdf', output_path=None, apply_filter_non_lyrics=False, keep_metadata_lines=False, pack_lines=False, max_line_length=80, \*\*kwargs)

Aggregator: render to ‘pdf’ or ‘text’.

- to=’pdf’: writes file to output_path (required).
- to=’text’: returns reconstructed text.

* **Parameters:**
  * **song** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str) | [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)]) – Raw text or parsed song data
  * **to** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Output format (‘pdf’ or ‘text’)
  * **output_path** ([`str`](https://docs.python.org/3/builtins/stdtypes.html#str)) – Path for PDF output (required for PDF)
  * **apply_filter_non_lyrics** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, filter out non-lyrics content
  * **keep_metadata_lines** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, keep metadata lines (like [Verse]) when filtering
  * **pack_lines** ([`bool`](https://docs.python.org/3/builtins/functions.html#bool)) – If True, pack short lines together for better space usage
  * **max_line_length** ([`int`](https://docs.python.org/3/builtins/functions.html#int)) – Maximum length for packed lines
  * **\*\*kwargs** – Additional arguments passed to rendering functions
* **Return type:**
  [`None`](https://docs.python.org/3/builtins/constants.html#None) | [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### sung.chords_and_lyrics.render_chords_and_lyrics_to_pdf(song, `*`, output_path, title=None, page_size='A4', margin=72, lyrics_font=None, chords_font=None, title_font=None, spacing_chord_lyrics=None, spacing_group=None, spacing_paragraph=None)

Render song to PDF with styling parameters. Accepts raw text or parsed song.

### sung.chords_and_lyrics.render_chords_and_lyrics_to_text(song)

Reconstruct fixed-width text from parsed song data.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### sung.chords_and_lyrics.resolve_page_size(page_size)

Resolve page size from string or return the object as-is.

* **Parameters:**
  **page_size** – Either a string (like “A4”, “LETTER”, “LEGAL”) or a page size object
* **Returns:**
  The appropriate page size object from reportlab

### sung.chords_and_lyrics.search_songs(title='', `*`, lyrics='', artist='', data=None)

Search for a song by title, lyrics, or artist.


# _autosummary/sung.chords_index.html.md

# sung.chords_index

A SQLite + FTS5 index of the chords-and-lyrics corpus, read without the corpus in memory.

The corpus ([`sung.chords_and_lyrics.get_lyrics_and_chords_dataset()`](_autosummary/sung.chords_and_lyrics.html.md#sung.chords_and_lyrics.get_lyrics_and_chords_dataset)) is a
~650 MB CSV: as a DataFrame it costs about 1.1 GB per process. This module
writes it once to one SQLite file (titles, artists, language, popularity, each
chart zlib-compressed, and an FTS5 table of the charts’ words) and reads that
file back piecemeal: the short columns for matching, the words for lyrics
search, one chart at a time.

#### NOTE
The corpus’s `popularity` column is the Spotify *artist* popularity (0-100), copied
onto every song row by the dataset’s scraper: constant per artist, integer-valued,
a snapshot no later than March 2022. Sorting by it sorts by artist, with arbitrary
order inside an artist. Treat it as an artist-level prior, not a song signal.

It imports only the standard library, so a web worker that serves from the
index never loads pandas (thorwhalen/sung#17). Building it does load the corpus
(through pandas), so run [`build_chords_index()`](_autosummary/sung.chords_index.html.md#sung.chords_index.build_chords_index) once, apart from any server.
Ranking and fuzzy matching are the consumer’s business (`songleaf`,
`scoreseek`); this module only stores and fetches.

```pycon
>>> import os, tempfile
>>> rows = [
...     (1, "The Band", "Paper Boats", "G\nPaper boats drift", "en", 3),
...     (2, "Other", "Quiet Road", "C\nquiet road", "en", 1),
... ]
>>> path = os.path.join(tempfile.mkdtemp(), INDEX_NAME)
>>> build_chords_index(path, rows=rows)["songs"]
2
>>> read_columns(path)["titles"]
['Paper Boats', 'Quiet Road']
>>> rows_with_words(path, ["boats"])
[0]
>>> print(read_chart(path, 0))
G
Paper boats drift
```

### Module Attributes

| [`CHORDS_AND_LYRICS_ZIP_ENVVAR`](_autosummary/sung.chords_index.html.md#sung.chords_index.CHORDS_AND_LYRICS_ZIP_ENVVAR)   | Environment variable naming a local copy of the corpus zip.                                                                                           |
|---------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`INDEX_NAME`](_autosummary/sung.chords_index.html.md#sung.chords_index.INDEX_NAME)                     | The index's file name; it lives beside the corpus zip by convention.                                                                                  |
| [`CHORDS_INDEX_ENVVAR`](_autosummary/sung.chords_index.html.md#sung.chords_index.CHORDS_INDEX_ENVVAR)            | Environment variable naming the index file.                                                                                                           |
| [`CORPUS_COLUMNS`](_autosummary/sung.chords_index.html.md#sung.chords_index.CORPUS_COLUMNS)                 | The corpus columns the index is built from, in the order `rows` gives them: song id, artist, title, chart (chords over lyrics), language, popularity. |
| [`COLUMN_NAMES`](_autosummary/sung.chords_index.html.md#sung.chords_index.COLUMN_NAMES)                   | What [`read_columns()`](_autosummary/sung.chords_index.html.md#sung.chords_index.read_columns) returns, in row order.                                                           |

### Functions

| [`build_chords_index`](_autosummary/sung.chords_index.html.md#sung.chords_index.build_chords_index)(path, \*[, rows, batch_size])   | Write the index to `path`; return its song count, size and build time.                                         |
|-----------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|
| [`connect`](_autosummary/sung.chords_index.html.md#sung.chords_index.connect)(path)                                      | A read-only connection to the index, closed on exit of a `with` block.                                         |
| [`corpus_rows`](_autosummary/sung.chords_index.html.md#sung.chords_index.corpus_rows)(\*[, zip_path])                        | The corpus's rows, loaded through pandas (see `get_lyrics_and_chords_dataset`).                                |
| [`dataframe_rows`](_autosummary/sung.chords_index.html.md#sung.chords_index.dataframe_rows)(df)                                 | The rows [`build_chords_index()`](_autosummary/sung.chords_index.html.md#sung.chords_index.build_chords_index) takes, from a corpus DataFrame. |
| [`index_version`](_autosummary/sung.chords_index.html.md#sung.chords_index.index_version)(path)                                | `(mtime_ns, size)` of the index file, or `None`: changes when it is rebuilt.                                   |
| [`local_chords_and_lyrics_zip`](_autosummary/sung.chords_index.html.md#sung.chords_index.local_chords_and_lyrics_zip)()                      | Return the path of a local copy of the chords-and-lyrics zip, or `None`.                                       |
| [`local_chords_index`](_autosummary/sung.chords_index.html.md#sung.chords_index.local_chords_index)()                               | Return the path of a local index file, or `None`.                                                              |
| [`read_chart`](_autosummary/sung.chords_index.html.md#sung.chords_index.read_chart)(path, row)                              | The chart (chords over lyrics) of `row`; `""` for a row not in the index.                                      |
| [`read_columns`](_autosummary/sung.chords_index.html.md#sung.chords_index.read_columns)(path)                                 | The short columns ([`COLUMN_NAMES`](_autosummary/sung.chords_index.html.md#sung.chords_index.COLUMN_NAMES)), each a list in row order.   |
| [`read_meta`](_autosummary/sung.chords_index.html.md#sung.chords_index.read_meta)(path)                                    | What the build recorded: song count and build time.                                                            |
| [`rows_with_words`](_autosummary/sung.chords_index.html.md#sung.chords_index.rows_with_words)(path, words)                       | The rows whose chart contains every one of `words` (whole words, any case).                                    |

### sung.chords_index.CHORDS_AND_LYRICS_ZIP_ENVVAR *= 'SUNG_CHORDS_AND_LYRICS_ZIP'*

Environment variable naming a local copy of the corpus zip.

### sung.chords_index.CHORDS_INDEX_ENVVAR *= 'SUNG_CHORDS_INDEX'*

Environment variable naming the index file.

### sung.chords_index.COLUMN_NAMES *= ('ids', 'titles', 'artists', 'langs', 'popularity')*

What [`read_columns()`](_autosummary/sung.chords_index.html.md#sung.chords_index.read_columns) returns, in row order. `popularity` is Spotify *artist*
popularity (constant per artist, a 2022 snapshot), not a song signal.

### sung.chords_index.CORPUS_COLUMNS *= ('Unnamed: 0', 'artist_name', 'song_name', 'chords&lyrics', 'lang', 'popularity')*

The corpus columns the index is built from, in the order `rows` gives them:
song id, artist, title, chart (chords over lyrics), language, popularity.

### sung.chords_index.INDEX_NAME *= 'chords-and-lyrics.sqlite'*

The index’s file name; it lives beside the corpus zip by convention.

### sung.chords_index.build_chords_index(path, `*`, rows=None, batch_size=5000)

Write the index to `path`; return its song count, size and build time.

`rows` are tuples in [`CORPUS_COLUMNS`](_autosummary/sung.chords_index.html.md#sung.chords_index.CORPUS_COLUMNS) order (default:
[`corpus_rows()`](_autosummary/sung.chords_index.html.md#sung.chords_index.corpus_rows), which loads the corpus). Row `n` of `rows` is row
`n` of the index. The `popularity` stored is the corpus’s, which is Spotify
*artist* popularity (see the module docstring), not song popularity. The file is written beside `path` and moved into place
when complete, so a reader never sees half an index.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)

### sung.chords_index.connect(path)

A read-only connection to the index, closed on exit of a `with` block.

One connection per call is safe across threads. Raises `FileNotFoundError`
when there is no index at `path`.

### sung.chords_index.corpus_rows(`*`, zip_path=None)

The corpus’s rows, loaded through pandas (see `get_lyrics_and_chords_dataset`).

`zip_path` defaults to [`local_chords_and_lyrics_zip()`](_autosummary/sung.chords_index.html.md#sung.chords_index.local_chords_and_lyrics_zip) (and, failing
that, a download through haggle): a consumer that keeps the zip elsewhere
passes it.

* **Return type:**
  [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]

### sung.chords_index.dataframe_rows(df)

The rows [`build_chords_index()`](_autosummary/sung.chords_index.html.md#sung.chords_index.build_chords_index) takes, from a corpus DataFrame.

* **Return type:**
  [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable)[[`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)]

### sung.chords_index.index_version(path)

`(mtime_ns, size)` of the index file, or `None`: changes when it is rebuilt.

### sung.chords_index.local_chords_and_lyrics_zip()

Return the path of a local copy of the chords-and-lyrics zip, or `None`.

Looks at `$SUNG_CHORDS_AND_LYRICS_ZIP` first, then at where `haggle`
keeps its downloads (`$HAGGLE_ROOTDIR/zips/<owner>/<dataset>.zip`, root
defaulting to `~/haggle`). The haggle layout is replicated rather than
asked of haggle, because importing haggle imports `kaggle`, which
authenticates against Kaggle at import time, even for a cached file.

### sung.chords_index.local_chords_index()

Return the path of a local index file, or `None`.

`$SUNG_CHORDS_INDEX` first (an error if it names no file), then
[`INDEX_NAME`](_autosummary/sung.chords_index.html.md#sung.chords_index.INDEX_NAME) beside the local corpus zip
([`local_chords_and_lyrics_zip()`](_autosummary/sung.chords_index.html.md#sung.chords_index.local_chords_and_lyrics_zip)). An index kept elsewhere (songleaf
keeps its own under its data root) is found only through the variable, or
passed by path to the readers.

### sung.chords_index.read_chart(path, row)

The chart (chords over lyrics) of `row`; `""` for a row not in the index.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### sung.chords_index.read_columns(path)

The short columns ([`COLUMN_NAMES`](_autosummary/sung.chords_index.html.md#sung.chords_index.COLUMN_NAMES)), each a list in row order.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)]

### sung.chords_index.read_meta(path)

What the build recorded: song count and build time.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

### sung.chords_index.rows_with_words(path, words)

The rows whose chart contains every one of `words` (whole words, any case).

Words are matched as FTS5 tokens (`unicode61`: `_` separates words,
accents are kept). Tokenizing a query is the caller’s business: pass words,
not a sentence. No words, no rows.

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`int`](https://docs.python.org/3/builtins/functions.html#int)]


# _autosummary/sung.playlists.html.md

# sung.playlists

Build Spotify playlists from human-friendly song descriptors.

Given a list of “song descriptors” — things like `"Clocks"`,
`"Clocks - Coldplay"`, `("Believer", "Imagine Dragons")`, or
`{"name": "Fix You", "artist": "Coldplay"}` — resolve each to a Spotify
track and create a playlist in one call.

Example:

```default
>>> from sung.playlists import playlist_from_songs
>>> playlist, report = playlist_from_songs(
...     [
...         ("Clocks", "Coldplay"),
...         "Radioactive - Imagine Dragons",
...         {"name": "Believer", "artist": "Imagine Dragons"},
...     ],
...     playlist_name="My Mix",
... )
>>> playlist.playlist_url
'https://open.spotify.com/playlist/...'
```

The lower-level [`resolve_song()`](_autosummary/sung.playlists.html.md#sung.playlists.resolve_song) returns the chosen match plus the full
ranked candidate list, which the CLI uses to surface ambiguous matches.

### Functions

| [`parse_song_descriptor`](_autosummary/sung.playlists.html.md#sung.playlists.parse_song_descriptor)(descriptor)             | Parse a song descriptor into `(name, artist_or_None)`.                 |
|------------------------------------------------------------------------------------------------|------------------------------------------------------------------------|
| [`playlist_from_songs`](_autosummary/sung.playlists.html.md#sung.playlists.playlist_from_songs)(descriptors[, ...])       | Search for each song, then create a playlist with the resolved tracks. |
| [`resolve_song`](_autosummary/sung.playlists.html.md#sung.playlists.resolve_song)(descriptor, \*[, market, ...])   | Resolve one song descriptor to a Spotify track via search + ranking.   |
| [`resolve_songs`](_autosummary/sung.playlists.html.md#sung.playlists.resolve_songs)(descriptors, \*[, market, ...]) | Resolve a list of descriptors.                                         |

### Classes

| [`SongMatch`](_autosummary/sung.playlists.html.md#sung.playlists.SongMatch)(descriptor, query_name, ...[, ...])   | Result of resolving a single song descriptor.   |
|--------------------------------------------------------------------------------------------------|-------------------------------------------------|

### *class* sung.playlists.SongMatch(descriptor, query_name, query_artist, track_id, track_name, artist_names=list(), album_name=None, popularity=None, score=0.0, candidates=list(), ambiguous=False, not_found=False)

Bases: [`object`](https://docs.python.org/3/builtins/functions.html#object)

Result of resolving a single song descriptor.

### sung.playlists.parse_song_descriptor(descriptor)

Parse a song descriptor into `(name, artist_or_None)`.

Accepts:

- a plain string: `"Clocks"`
- `"Title - Artist"` or `"Title — Artist"` or `"Title by Artist"`
- a 2-tuple/list `(name, artist)`
- a dict with `name`/`title` and optional `artist`/`artists`

```pycon
>>> parse_song_descriptor("Clocks")
('Clocks', None)
>>> parse_song_descriptor("Clocks - Coldplay")
('Clocks', 'Coldplay')
>>> parse_song_descriptor("Clocks by Coldplay")
('Clocks', 'Coldplay')
>>> parse_song_descriptor("Stand by Me by Ben E. King")
('Stand by Me', 'Ben E. King')
>>> parse_song_descriptor(("Believer", "Imagine Dragons"))
('Believer', 'Imagine Dragons')
>>> parse_song_descriptor({"name": "Fix You", "artist": "Coldplay"})
('Fix You', 'Coldplay')
```

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]]

### sung.playlists.playlist_from_songs(descriptors, playlist_name='New Playlist', `*`, public=True, market=None, search_limit=10, skip_missing=True, client=None)

Search for each song, then create a playlist with the resolved tracks.

Returns `(playlist, matches)`. `playlist` is `None` if no songs
resolved. `matches` is the list of [`SongMatch`](_autosummary/sung.playlists.html.md#sung.playlists.SongMatch) results — one
per descriptor — including any that were `not_found` or `ambiguous`.

Use `skip_missing=False` to raise instead of silently dropping
descriptors that could not be resolved.

* **Return type:**
  [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple)[[`Optional`](https://docs.python.org/3/library/typing.html#typing.Optional)[[`Playlist`](_autosummary/sung.base.html.md#sung.base.Playlist)], [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`SongMatch`](_autosummary/sung.playlists.html.md#sung.playlists.SongMatch)]]

### sung.playlists.resolve_song(descriptor, `*`, market=None, search_limit=10, ambiguous_score_gap=10.0, client=None)

Resolve one song descriptor to a Spotify track via search + ranking.

Returns a [`SongMatch`](_autosummary/sung.playlists.html.md#sung.playlists.SongMatch) with the best candidate selected. The match
is flagged `ambiguous` when the top two candidates score within
`ambiguous_score_gap` of each other (callers may want to confirm).

A string such as `"Stand by Me"` can be a title and an artist or a title alone. It
is read as a title and an artist first; when that finds no such song by that artist,
the whole text is searched as a title, and kept if a track has that title.

* **Return type:**
  [`SongMatch`](_autosummary/sung.playlists.html.md#sung.playlists.SongMatch)

### sung.playlists.resolve_songs(descriptors, `*`, market=None, search_limit=10, client=None)

Resolve a list of descriptors. See [`resolve_song()`](_autosummary/sung.playlists.html.md#sung.playlists.resolve_song).

* **Return type:**
  [`list`](https://docs.python.org/3/builtins/stdtypes.html#list)[[`SongMatch`](_autosummary/sung.playlists.html.md#sung.playlists.SongMatch)]


# _autosummary/sung.pydantic_models.html.md

# sung.pydantic_models

Pydantic models generated by datamodel-codegen using the Spotify API OpenAPI spec.

python -m datamodel_code_generator –url [https://raw.githubusercontent.com/sonallux/spotify-web-api/refs/heads/main/fixed-spotify-open-api.yml](https://raw.githubusercontent.com/sonallux/spotify-web-api/refs/heads/main/fixed-spotify-open-api.yml) –input-file-type openapi –output pydantic_models.py

I used

[https://raw.githubusercontent.com/sonallux/spotify-web-api/refs/heads/main/fixed-spotify-open-api.yml](https://raw.githubusercontent.com/sonallux/spotify-web-api/refs/heads/main/fixed-spotify-open-api.yml)

because that version claims to be more correct than the official Spotify API spec:

[https://developer.spotify.com/reference/web-api/open-api-schema.yaml](https://developer.spotify.com/reference/web-api/open-api-schema.yaml)

### Classes

| [`AlbumBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AlbumBase)(\*, album_type, total_tracks, ...)       |    |
|-----------------------------------------------------------------------------------------------------|----|
| [`AlbumGroup`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AlbumGroup)(\*values)                               |    |
| [`AlbumObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AlbumObject)(\*, album_type, total_tracks, ...)     |    |
| [`AlbumRestrictionObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AlbumRestrictionObject)(\*[, reason])               |    |
| [`AlbumType`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AlbumType)(\*values)                                |    |
| [`ArtistDiscographyAlbumObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ArtistDiscographyAlbumObject)(\*, album_type, ...)  |    |
| [`ArtistObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ArtistObject)(\*[, external_urls, followers, ...])  |    |
| [`AudioAnalysisObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AudioAnalysisObject)(\*[, meta, track, bars, ...])  |    |
| [`AudioFeaturesObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AudioFeaturesObject)(\*[, acousticness, ...])       |    |
| [`AudiobookBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AudiobookBase)(\*, authors, available_markets, ...) |    |
| [`AudiobookObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AudiobookObject)(\*, authors, ...[, edition])       |    |
| [`AuthorObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AuthorObject)(\*[, name])                           |    |
| [`CategoryObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CategoryObject)(\*, href, icons, id, name)          |    |
| [`ChapterBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ChapterBase)(\*, audio_preview_url[, ...])          |    |
| [`ChapterObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ChapterObject)(\*, audio_preview_url[, ...])        |    |
| [`ChapterRestrictionObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ChapterRestrictionObject)(\*[, reason])             |    |
| [`ContextObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ContextObject)(\*[, type, href, ...])               |    |
| [`CopyrightObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CopyrightObject)(\*[, text, type])                  |    |
| [`CurrentlyPlayingContextObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CurrentlyPlayingContextObject)(\*[, device, ...])   |    |
| [`CurrentlyPlayingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CurrentlyPlayingObject)(\*[, context, ...])         |    |
| [`CursorObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CursorObject)(\*[, after, before])                  |    |
| [`CursorPagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CursorPagingObject)(\*[, href, limit, next, ...])   |    |
| [`CursorPagingPlayHistoryObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CursorPagingPlayHistoryObject)(\*[, href, ...])     |    |
| [`CursorPagingSimplifiedArtistObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CursorPagingSimplifiedArtistObject)(\*[, ...])      |    |
| [`DeviceObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.DeviceObject)(\*[, id, is_active, ...])             |    |
| [`DisallowsObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.DisallowsObject)(\*[, interrupting_playback, ...])  |    |
| [`EpisodeBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.EpisodeBase)(\*, audio_preview_url, ...[, ...])     |    |
| [`EpisodeObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.EpisodeObject)(\*, audio_preview_url, ...[, ...])   |    |
| [`EpisodeRestrictionObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.EpisodeRestrictionObject)(\*[, reason])             |    |
| [`ErrorObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ErrorObject)(\*, status, message)                   |    |
| [`ExplicitContentSettingsObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ExplicitContentSettingsObject)(\*[, ...])           |    |
| [`ExternalIdObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ExternalIdObject)(\*[, isrc, ean, upc])             |    |
| [`ExternalUrlObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ExternalUrlObject)(\*[, spotify])                   |    |
| [`FollowersObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.FollowersObject)(\*[, href, total])                 |    |
| [`ImageObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ImageObject)(\*, url, height, width)                |    |
| [`Key`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Key)([root])                                        |    |
| [`LinkedTrackObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.LinkedTrackObject)(\*[, external_urls, href, ...])  |    |
| [`Loudness`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Loudness)([root])                                   |    |
| [`Meta`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Meta)(\*[, analyzer_version, platform, ...])        |    |
| [`Mode`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Mode)([root])                                       |    |
| [`Mode1`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Mode1)(\*values)                                    |    |
| [`NarratorObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.NarratorObject)(\*[, name])                         |    |
| [`PagingArtistDiscographyAlbumObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingArtistDiscographyAlbumObject)(\*, href, ...)  |    |
| [`PagingArtistObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingArtistObject)(\*, href, limit, next, ...)     |    |
| [`PagingFeaturedPlaylistObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingFeaturedPlaylistObject)(\*[, message, ...])   |    |
| [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)(\*, href, limit, next, offset, ...)   |    |
| [`PagingPlaylistObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingPlaylistObject)(\*, href, limit, next, ...)   |    |
| [`PagingPlaylistTrackObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingPlaylistTrackObject)(\*, href, limit, ...)    |    |
| [`PagingSavedAlbumObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSavedAlbumObject)(\*, href, limit, next, ...) |    |
| [`PagingSavedAudiobookObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSavedAudiobookObject)(\*, href, limit, ...)   |    |
| [`PagingSavedEpisodeObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSavedEpisodeObject)(\*, href, limit, ...)     |    |
| [`PagingSavedShowObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSavedShowObject)(\*, href, limit, next, ...)  |    |
| [`PagingSavedTrackObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSavedTrackObject)(\*, href, limit, next, ...) |    |
| [`PagingSimplifiedAlbumObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSimplifiedAlbumObject)(\*, href, limit, ...)  |    |
| [`PagingSimplifiedAudiobookObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSimplifiedAudiobookObject)(\*, href, ...)     |    |
| [`PagingSimplifiedChapterObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSimplifiedChapterObject)(\*, href, ...)       |    |
| [`PagingSimplifiedEpisodeObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSimplifiedEpisodeObject)(\*, href, ...)       |    |
| [`PagingSimplifiedShowObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSimplifiedShowObject)(\*, href, limit, ...)   |    |
| [`PagingSimplifiedTrackObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingSimplifiedTrackObject)(\*, href, limit, ...)  |    |
| [`PagingTrackObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingTrackObject)(\*, href, limit, next, ...)      |    |
| [`PlayHistoryObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PlayHistoryObject)(\*[, track, played_at, context]) |    |
| [`PlaylistObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PlaylistObject)(\*[, collaborative, ...])           |    |
| [`PlaylistOwnerObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PlaylistOwnerObject)(\*[, external_urls, ...])      |    |
| [`PlaylistTrackObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PlaylistTrackObject)(\*[, added_at, added_by, ...]) |    |
| [`PlaylistTracksRefObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PlaylistTracksRefObject)(\*[, href, total])         |    |
| [`PlaylistUserObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PlaylistUserObject)(\*[, external_urls, ...])       |    |
| [`PrivateUserObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PrivateUserObject)(\*[, country, ...])              |    |
| [`PublicUserObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PublicUserObject)(\*[, display_name, ...])          |    |
| [`Queue`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Queue)([root])                                      |    |
| [`QueueObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.QueueObject)(\*[, currently_playing, queue])        |    |
| [`Reason`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Reason)(\*values)                                   |    |
| [`RecommendationSeedObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.RecommendationSeedObject)(\*[, ...])                |    |
| [`RecommendationsObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.RecommendationsObject)(\*, seeds, tracks)           |    |
| [`ReleaseDatePrecision`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ReleaseDatePrecision)(\*values)                     |    |
| [`ResumePointObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ResumePointObject)(\*[, fully_played, ...])         |    |
| [`SavedAlbumObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SavedAlbumObject)(\*[, added_at, album])            |    |
| [`SavedAudiobookObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SavedAudiobookObject)(\*[, added_at, audiobook])    |    |
| [`SavedEpisodeObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SavedEpisodeObject)(\*[, added_at, episode])        |    |
| [`SavedShowObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SavedShowObject)(\*[, added_at, show])              |    |
| [`SavedTrackObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SavedTrackObject)(\*[, added_at, track])            |    |
| [`SectionObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SectionObject)(\*[, start, duration, ...])          |    |
| [`SegmentObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SegmentObject)(\*[, start, duration, ...])          |    |
| [`ShowBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ShowBase)(\*, available_markets, copyrights, ...)   |    |
| [`ShowObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ShowObject)(\*, available_markets, copyrights, ...) |    |
| [`SimplifiedAlbumObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SimplifiedAlbumObject)(\*, album_type, ...[, ...])  |    |
| [`SimplifiedArtistObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SimplifiedArtistObject)(\*[, external_urls, ...])   |    |
| [`SimplifiedAudiobookObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SimplifiedAudiobookObject)(\*, authors, ...[, ...]) |    |
| [`SimplifiedChapterObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SimplifiedChapterObject)(\*, audio_preview_url)     |    |
| [`SimplifiedEpisodeObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SimplifiedEpisodeObject)(\*, ...[, language, ...])  |    |
| [`SimplifiedPlaylistObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SimplifiedPlaylistObject)(\*[, collaborative, ...]) |    |
| [`SimplifiedShowObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SimplifiedShowObject)(\*, available_markets, ...)   |    |
| [`SimplifiedTrackObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SimplifiedTrackObject)(\*[, artists, ...])          |    |
| [`Tempo`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Tempo)([root])                                      |    |
| [`TimeIntervalObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.TimeIntervalObject)(\*[, start, duration, ...])     |    |
| [`TimeSignature`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.TimeSignature)([root])                              |    |
| [`Track`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Track)(\*[, num_samples, duration, ...])            |    |
| [`TrackObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.TrackObject)(\*[, album, artists, ...])             |    |
| [`TrackRestrictionObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.TrackRestrictionObject)(\*[, reason])               |    |
| [`Type`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type)(\*values)                                     |    |
| [`Type10`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type10)(\*values)                                   |    |
| [`Type2`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type2)(\*values)                                    |    |
| [`Type3`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type3)(\*values)                                    |    |
| [`Type4`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type4)(\*values)                                    |    |
| [`Type5`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type5)(\*values)                                    |    |
| [`Type6`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type6)(\*values)                                    |    |
| [`Type7`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type7)(\*values)                                    |    |
| [`Type8`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type8)(\*values)                                    |    |
| [`Type9`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.Type9)(\*values)                                    |    |

### *class* sung.pydantic_models.AlbumBase(`*`, album_type, total_tracks, available_markets, external_urls, href, id, images, name, release_date, release_date_precision, restrictions=None, type, uri)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.AlbumGroup(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.AlbumObject(`*`, album_type, total_tracks, available_markets, external_urls, href, id, images, name, release_date, release_date_precision, restrictions=None, type, uri, artists, tracks, copyrights, external_ids, genres, label, popularity)

Bases: [`AlbumBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AlbumBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.AlbumRestrictionObject(`*`, reason=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.AlbumType(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.ArtistDiscographyAlbumObject(`*`, album_type, total_tracks, available_markets, external_urls, href, id, images, name, release_date, release_date_precision, restrictions=None, type, uri, artists, album_group)

Bases: [`SimplifiedAlbumObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.SimplifiedAlbumObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ArtistObject(`*`, external_urls=None, followers=None, genres=None, href=None, id=None, images=None, name=None, popularity=None, type=None, uri=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.AudioAnalysisObject(`*`, meta=None, track=None, bars=None, beats=None, sections=None, segments=None, tatums=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.AudioFeaturesObject(`*`, acousticness=None, analysis_url=None, danceability=None, duration_ms=None, energy=None, id=None, instrumentalness=None, key=None, liveness=None, loudness=None, mode=None, speechiness=None, tempo=None, time_signature=None, track_href=None, type=None, uri=None, valence=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.AudiobookBase(`*`, authors, available_markets, copyrights, description, html_description, edition=None, explicit, external_urls, href, id, images, languages, media_type, name, narrators, publisher, type, uri, total_chapters)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.AudiobookObject(`*`, authors, available_markets, copyrights, description, html_description, edition=None, explicit, external_urls, href, id, images, languages, media_type, name, narrators, publisher, type, uri, total_chapters, chapters)

Bases: [`AudiobookBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AudiobookBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.AuthorObject(`*`, name=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.CategoryObject(`*`, href, icons, id, name)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ChapterBase(`*`, audio_preview_url, available_markets=None, chapter_number, description, html_description, duration_ms, explicit, external_urls, href, id, images, is_playable, languages, name, release_date, release_date_precision, resume_point=None, type, uri, restrictions=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ChapterObject(`*`, audio_preview_url, available_markets=None, chapter_number, description, html_description, duration_ms, explicit, external_urls, href, id, images, is_playable, languages, name, release_date, release_date_precision, resume_point=None, type, uri, restrictions=None, audiobook)

Bases: [`ChapterBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ChapterBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ChapterRestrictionObject(`*`, reason=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ContextObject(`*`, type=None, href=None, external_urls=None, uri=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.CopyrightObject(`*`, text=None, type=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.CurrentlyPlayingContextObject(`*`, device=None, repeat_state=None, shuffle_state=None, context=None, timestamp=None, progress_ms=None, is_playing=None, item=None, currently_playing_type=None, actions=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.CurrentlyPlayingObject(`*`, context=None, timestamp=None, progress_ms=None, is_playing=None, item=None, currently_playing_type=None, actions=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.CursorObject(`*`, after=None, before=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.CursorPagingObject(`*`, href=None, limit=None, next=None, cursors=None, total=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.CursorPagingPlayHistoryObject(`*`, href=None, limit=None, next=None, cursors=None, total=None, items=None)

Bases: [`CursorPagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CursorPagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.CursorPagingSimplifiedArtistObject(`*`, href=None, limit=None, next=None, cursors=None, total=None, items=None)

Bases: [`CursorPagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.CursorPagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.DeviceObject(`*`, id=None, is_active=None, is_private_session=None, is_restricted=None, name=None, type=None, volume_percent=None, supports_volume=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.DisallowsObject(`*`, interrupting_playback=None, pausing=None, resuming=None, seeking=None, skipping_next=None, skipping_prev=None, toggling_repeat_context=None, toggling_shuffle=None, toggling_repeat_track=None, transferring_playback=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.EpisodeBase(`*`, audio_preview_url, description, html_description, duration_ms, explicit, external_urls, href, id, images, is_externally_hosted, is_playable, language=None, languages, name, release_date, release_date_precision, resume_point=None, type, uri, restrictions=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.EpisodeObject(`*`, audio_preview_url, description, html_description, duration_ms, explicit, external_urls, href, id, images, is_externally_hosted, is_playable, language=None, languages, name, release_date, release_date_precision, resume_point=None, type, uri, restrictions=None, show)

Bases: [`EpisodeBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.EpisodeBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.EpisodeRestrictionObject(`*`, reason=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ErrorObject(`*`, status, message)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ExplicitContentSettingsObject(`*`, filter_enabled=None, filter_locked=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ExternalIdObject(`*`, isrc=None, ean=None, upc=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ExternalUrlObject(`*`, spotify=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.FollowersObject(`*`, href=None, total=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ImageObject(`*`, url, height, width)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Key(root=PydanticUndefined)

Bases: `RootModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.LinkedTrackObject(`*`, external_urls=None, href=None, id=None, type=None, uri=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Loudness(root=PydanticUndefined)

Bases: `RootModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Meta(`*`, analyzer_version=None, platform=None, detailed_status=None, status_code=None, timestamp=None, analysis_time=None, input_process=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Mode(root=PydanticUndefined)

Bases: `RootModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Mode1(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.NarratorObject(`*`, name=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingArtistDiscographyAlbumObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingArtistObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingFeaturedPlaylistObject(`*`, message=None, playlists=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingObject(`*`, href, limit, next, offset, previous, total)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingPlaylistObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingPlaylistTrackObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSavedAlbumObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSavedAudiobookObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSavedEpisodeObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSavedShowObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSavedTrackObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSimplifiedAlbumObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSimplifiedAudiobookObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSimplifiedChapterObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSimplifiedEpisodeObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSimplifiedShowObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingSimplifiedTrackObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PagingTrackObject(`*`, href, limit, next, offset, previous, total, items=None)

Bases: [`PagingObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PagingObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PlayHistoryObject(`*`, track=None, played_at=None, context=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PlaylistObject(`*`, collaborative=None, description=None, external_urls=None, followers=None, href=None, id=None, images=None, name=None, owner=None, public=None, snapshot_id=None, tracks=None, type=None, uri=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PlaylistOwnerObject(`*`, external_urls=None, followers=None, href=None, id=None, type=None, uri=None, display_name=None)

Bases: [`PlaylistUserObject`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.PlaylistUserObject)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PlaylistTrackObject(`*`, added_at=None, added_by=None, is_local=None, track=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PlaylistTracksRefObject(`*`, href=None, total=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PlaylistUserObject(`*`, external_urls=None, followers=None, href=None, id=None, type=None, uri=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PrivateUserObject(`*`, country=None, display_name=None, email=None, explicit_content=None, external_urls=None, followers=None, href=None, id=None, images=None, product=None, type=None, uri=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.PublicUserObject(`*`, display_name=None, external_urls=None, followers=None, href=None, id=None, images=None, type=None, uri=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Queue(root=PydanticUndefined)

Bases: `RootModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.QueueObject(`*`, currently_playing=None, queue=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Reason(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.RecommendationSeedObject(`*`, afterFilteringSize=None, afterRelinkingSize=None, href=None, id=None, initialPoolSize=None, type=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.RecommendationsObject(`*`, seeds, tracks)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ReleaseDatePrecision(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.ResumePointObject(`*`, fully_played=None, resume_position_ms=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SavedAlbumObject(`*`, added_at=None, album=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SavedAudiobookObject(`*`, added_at=None, audiobook=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SavedEpisodeObject(`*`, added_at=None, episode=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SavedShowObject(`*`, added_at=None, show=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SavedTrackObject(`*`, added_at=None, track=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SectionObject(`*`, start=None, duration=None, confidence=None, loudness=None, tempo=None, tempo_confidence=None, key=None, key_confidence=None, mode=None, mode_confidence=None, time_signature=None, time_signature_confidence=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SegmentObject(`*`, start=None, duration=None, confidence=None, loudness_start=None, loudness_max=None, loudness_max_time=None, loudness_end=None, pitches=None, timbre=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ShowBase(`*`, available_markets, copyrights, description, html_description, explicit, external_urls, href, id, images, is_externally_hosted, languages, media_type, name, publisher, type, uri, total_episodes)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.ShowObject(`*`, available_markets, copyrights, description, html_description, explicit, external_urls, href, id, images, is_externally_hosted, languages, media_type, name, publisher, type, uri, total_episodes, episodes)

Bases: [`ShowBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ShowBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SimplifiedAlbumObject(`*`, album_type, total_tracks, available_markets, external_urls, href, id, images, name, release_date, release_date_precision, restrictions=None, type, uri, artists)

Bases: [`AlbumBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AlbumBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SimplifiedArtistObject(`*`, external_urls=None, href=None, id=None, name=None, type=None, uri=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SimplifiedAudiobookObject(`*`, authors, available_markets, copyrights, description, html_description, edition=None, explicit, external_urls, href, id, images, languages, media_type, name, narrators, publisher, type, uri, total_chapters)

Bases: [`AudiobookBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.AudiobookBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SimplifiedChapterObject(`*`, audio_preview_url, available_markets=None, chapter_number, description, html_description, duration_ms, explicit, external_urls, href, id, images, is_playable, languages, name, release_date, release_date_precision, resume_point=None, type, uri, restrictions=None)

Bases: [`ChapterBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ChapterBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SimplifiedEpisodeObject(`*`, audio_preview_url, description, html_description, duration_ms, explicit, external_urls, href, id, images, is_externally_hosted, is_playable, language=None, languages, name, release_date, release_date_precision, resume_point=None, type, uri, restrictions=None)

Bases: [`EpisodeBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.EpisodeBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SimplifiedPlaylistObject(`*`, collaborative=None, description=None, external_urls=None, href=None, id=None, images=None, name=None, owner=None, public=None, snapshot_id=None, tracks=None, type=None, uri=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SimplifiedShowObject(`*`, available_markets, copyrights, description, html_description, explicit, external_urls, href, id, images, is_externally_hosted, languages, media_type, name, publisher, type, uri, total_episodes)

Bases: [`ShowBase`](_autosummary/sung.pydantic_models.html.md#sung.pydantic_models.ShowBase)

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.SimplifiedTrackObject(`*`, artists=None, available_markets=None, disc_number=None, duration_ms=None, explicit=None, external_urls=None, href=None, id=None, is_playable=None, linked_from=None, restrictions=None, name=None, preview_url=None, track_number=None, type=None, uri=None, is_local=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Tempo(root=PydanticUndefined)

Bases: `RootModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.TimeIntervalObject(`*`, start=None, duration=None, confidence=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.TimeSignature(root=PydanticUndefined)

Bases: `RootModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Track(`*`, num_samples=None, duration=None, sample_md5=None, offset_seconds=None, window_seconds=None, analysis_sample_rate=None, analysis_channels=None, end_of_fade_in=None, start_of_fade_out=None, loudness=None, tempo=None, tempo_confidence=None, time_signature=None, time_signature_confidence=None, key=None, key_confidence=None, mode=None, mode_confidence=None, codestring=None, code_version=None, echoprintstring=None, echoprint_version=None, synchstring=None, synch_version=None, rhythmstring=None, rhythm_version=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.TrackObject(`*`, album=None, artists=None, available_markets=None, disc_number=None, duration_ms=None, explicit=None, external_ids=None, external_urls=None, href=None, id=None, is_playable=None, linked_from=None, restrictions=None, name=None, popularity=None, preview_url=None, track_number=None, type, uri=None, is_local=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.TrackRestrictionObject(`*`, reason=None)

Bases: `BaseModel`

#### model_config *: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar)[ConfigDict]* *= {}*

Configuration for the model, should be a dictionary conforming to [`ConfigDict`][pydantic.config.ConfigDict].

### *class* sung.pydantic_models.Type(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.Type10(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.Type2(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.Type3(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.Type4(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.Type5(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.Type6(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.Type7(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.Type8(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)

### *class* sung.pydantic_models.Type9(\*values)

Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum)


# _autosummary/sung.tools.html.md

# sung.tools

Tools using sung

### Functions

| [`get_content_bytes`](_autosummary/sung.tools.html.md#sung.tools.get_content_bytes)(key[, max_age, ...])         | Get bytes of content from `thorwhalen/content`, automatically caching locally.   |
|-------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------|
| `get_github_table`(key[, max_age, ...])                                                         |                                                                                  |
| [`raw_github_url`](_autosummary/sung.tools.html.md#sung.tools.raw_github_url)([path, repo_stub, branch, ...]) | Return the raw github url for a given path in a given repo and branch.           |

### Classes

| `TracksAnalysis`(playlist)   |    |
|------------------------------|----|

### sung.tools.get_content_bytes(key, max_age=None, \*, cache_locally=False, content_url=<function raw_github_url>)

Get bytes of content from `thorwhalen/content`, automatically caching locally.

```text
# add max_age=1e-6 if you want to update the data with the remote data
b = get_content_bytes('tables/csv/projects.csv', max_age=None)
```

### sung.tools.raw_github_url(path=None, `*`, repo_stub='thorwhalen/sung_content', branch=None, url_prefix='https://raw.githubusercontent.com')

Return the raw github url for a given path in a given repo and branch.

By default, the repo_stub is ‘thorwhalen/sung_content’ and the branch is ‘main’.

```pycon
>>> raw_github_url('parquet/greatest_500_songs.parquet')
'https://raw.githubusercontent.com/thorwhalen/sung_content/main/parquet/greatest_500_songs.parquet'
```

If the path is not given, return a partial function that takes the path as argument.
That is, will make a “path to url” function for a given repo and branch.

```pycon
>>> get_url = raw_github_url(repo_stub='thorwhalen/content', branch='master')
>>> get_url('tables/csv/named_urls.csv')
'https://raw.githubusercontent.com/thorwhalen/content/master/tables/csv/named_urls.csv'
```


# _autosummary/sung.util.html.md

# sung.util

Utility functions for the sung package.

### Module Attributes

| [`TOKEN_CACHE_ENV`](_autosummary/sung.util.html.md#sung.util.TOKEN_CACHE_ENV)   | Environment variable naming the file that caches the Spotify OAuth token.   |
|--------------------------------------------------------------------|-----------------------------------------------------------------------------|

### Functions

| [`cast_track_key`](_autosummary/sung.util.html.md#sung.util.cast_track_key)(track_key[, target_kind, ...])   | Convert a Spotify track key between different formats.                                                                     |
|--------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------|
| `coalesce_string_values`(d, \*\*coalece_kwargs)                                                  |                                                                                                                            |
| [`convert_date`](_autosummary/sung.util.html.md#sung.util.convert_date)(date_str[, read_formats])          | Convert a date string to a standard format (YYYY-MM-DD).                                                                   |
| [`default_token_cache_path`](_autosummary/sung.util.html.md#sung.util.default_token_cache_path)()                      | Where the Spotify OAuth token is cached: `$SUNG_SPOTIFY_TOKEN_CACHE`, else `~/.local/share/sung/spotify_token.json`.       |
| `df_extraction`(extractor_func, df)                                                              |                                                                                                                            |
| `df_extractor`(spec)                                                                             |                                                                                                                            |
| `ensure_client`([client])                                                                        |                                                                                                                            |
| `ensure_extractor`(x)                                                                            |                                                                                                                            |
| [`ensure_playlist_id`](_autosummary/sung.util.html.md#sung.util.ensure_playlist_id)(playlist_spec)               | Ensure that a playlist ID is in the correct format.                                                                        |
| `extractor`(spec)                                                                                |                                                                                                                            |
| [`get_config`](_autosummary/sung.util.html.md#sung.util.get_config)(config_name)                         | Get the value of a configuration variable.                                                                                 |
| [`get_spotify_client`](_autosummary/sung.util.html.md#sung.util.get_spotify_client)([client, ensure_scope, ...]) | Get a Spotify client.                                                                                                      |
| `get_spotify_creds`(\*\*client_creds_kwargs)                                                     |                                                                                                                            |
| [`get_spotify_oauth_creds`](_autosummary/sung.util.html.md#sung.util.get_spotify_oauth_creds)(\*\*oauth_kwargs)       | A `SpotifyOAuth`; its token cache defaults to [`default_token_cache_path()`](_autosummary/sung.util.html.md#sung.util.default_token_cache_path). |
| `identity`(x)                                                                                    |                                                                                                                            |
| `is_extractor`(x)                                                                                |                                                                                                                            |
| [`model_field_descriptions`](_autosummary/sung.util.html.md#sung.util.model_field_descriptions)(model)                 | The `{field_name: description}` of a pydantic model (blank ones skipped).                                                  |
| [`move_columns_to_back`](_autosummary/sung.util.html.md#sung.util.move_columns_to_back)(df, columns, \*[, ...])    | Returns a copy of df with given columns in the back, in the order given.                                                   |
| [`move_columns_to_front`](_autosummary/sung.util.html.md#sung.util.move_columns_to_front)(df, columns, \*[, ...])   | Returns a copy of df with given columns in the front, in the order given.                                                  |
| `pop_client_id_and_secret`(kwargs)                                                               |                                                                                                                            |
| [`strip_values`](_autosummary/sung.util.html.md#sung.util.strip_values)(d)                                 | Return a new dictionary with all string values stripped.                                                                   |

### sung.util.TOKEN_CACHE_ENV *= 'SUNG_SPOTIFY_TOKEN_CACHE'*

Environment variable naming the file that caches the Spotify OAuth token.

### sung.util.cast_track_key(track_key, target_kind='uri', `*`, src_kind=None)

Convert a Spotify track key between different formats.

* **Parameters:**
  * **convert** ( *- track_key - the track key to*)
  * **to** ( *- target_kind - the format to convert*)
  * **key** ( *- src_kind - the format* *of* *the input track*)
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  The track key in the target format.

### Examples

```pycon
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh")
'spotify:track:4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("spotify:track:4iV5W9uYEdYUVa79Axb7Rh", target_kind="id")
'4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh", "url")
'https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key('https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh', "href")
'https://api.spotify.com/v1/tracks/4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh", "uri")
'spotify:track:4iV5W9uYEdYUVa79Axb7Rh'
```

The query string and the language of a link copied from Spotify are dropped:

```pycon
>>> cast_track_key("https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh?si=abc", "id")
'4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("https://open.spotify.com/intl-fr/track/4iV5W9uYEdYUVa79Axb7Rh", "id")
'4iV5W9uYEdYUVa79Axb7Rh'
```

### sung.util.convert_date(date_str, read_formats=('%Y-%m-%d', '%Y', '%Y-%m'))

Convert a date string to a standard format (YYYY-MM-DD).

### sung.util.default_token_cache_path()

Where the Spotify OAuth token is cached: `$SUNG_SPOTIFY_TOKEN_CACHE`, else
`~/.local/share/sung/spotify_token.json`.

Never the current directory: spotipy’s own default is `.cache` in the working
directory, which leaves a refresh token in every folder sung is run from
(including synced and shared ones).

```pycon
>>> default_token_cache_path().endswith("spotify_token.json") or bool(os.environ.get(TOKEN_CACHE_ENV))
True
```

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### sung.util.ensure_playlist_id(playlist_spec)

Ensure that a playlist ID is in the correct format.

* **Parameters:**
  * **id** ( *- playlist_spec - a playlist*)
  * **uri**
  * **href** (*url or*)
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  The playlist ID. The query string (e.g. `?si=...`) and the language
  (e.g. `intl-fr/`) of a link are dropped; a string matching no known format
  is returned as is (assumed to be an id).

### Examples

```pycon
>>> ensure_playlist_id("37i9dQZF1DXcBWIGoYBM5M")
'37i9dQZF1DXcBWIGoYBM5M'
>>> ensure_playlist_id("spotify:playlist:37i9dQZF1DXcBWIGoYBM5M")
'37i9dQZF1DXcBWIGoYBM5M'
>>> ensure_playlist_id("https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M")
'37i9dQZF1DXcBWIGoYBM5M'
>>> ensure_playlist_id("https://api.spotify.com/v1/playlists/37i9dQZF1DXcBWIGoYBM5M")
'37i9dQZF1DXcBWIGoYBM5M'
>>> ensure_playlist_id("https://open.spotify.com/playlist/37i9dQZF1DXcBWIGoYBM5M?si=abc")
'37i9dQZF1DXcBWIGoYBM5M'
```

### sung.util.ensure_track_id(track_key, `*`, target_kind='id', src_kind=None)

Convert a Spotify track key between different formats.

* **Parameters:**
  * **convert** ( *- track_key - the track key to*)
  * **to** ( *- target_kind - the format to convert*)
  * **key** ( *- src_kind - the format* *of* *the input track*)
* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)
* **Returns:**
  The track key in the target format.

### Examples

```pycon
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh")
'spotify:track:4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("spotify:track:4iV5W9uYEdYUVa79Axb7Rh", target_kind="id")
'4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh", "url")
'https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key('https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh', "href")
'https://api.spotify.com/v1/tracks/4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("4iV5W9uYEdYUVa79Axb7Rh", "uri")
'spotify:track:4iV5W9uYEdYUVa79Axb7Rh'
```

The query string and the language of a link copied from Spotify are dropped:

```pycon
>>> cast_track_key("https://open.spotify.com/track/4iV5W9uYEdYUVa79Axb7Rh?si=abc", "id")
'4iV5W9uYEdYUVa79Axb7Rh'
>>> cast_track_key("https://open.spotify.com/intl-fr/track/4iV5W9uYEdYUVa79Axb7Rh", "id")
'4iV5W9uYEdYUVa79Axb7Rh'
```

### sung.util.get_config(config_name)

Get the value of a configuration variable.

* **Return type:**
  [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)

### sung.util.get_spotify_client(client=None, `*`, ensure_scope='', scope='', auth=None, requests_session=True, client_credentials_manager=None, oauth_manager=None, auth_manager=None, proxies=None, requests_timeout=5, status_forcelist=None, retries=3, status_retries=3, backoff_factor=0.3, language=None, client_id=None, client_secret=None, redirect_uri=None, state=None, cache_path=None, username=None, show_dialog=False, open_browser=True, cache_handler=None)

Get a Spotify client.

* **Parameters:**
  * **client** ( *- \*\*kwargs - additional arguments to pass to the Spotify*)
  * **auth_manager**
  * **client**
  * **client**

The purpose of having scope and ensure_scope is to allow you to ensure some needed
scopes exist when a code block is asking for a Spotify client with it’s own
scope desires.

### sung.util.get_spotify_oauth_creds(\*\*oauth_kwargs)

A `SpotifyOAuth`; its token cache defaults to [`default_token_cache_path()`](_autosummary/sung.util.html.md#sung.util.default_token_cache_path).

Pass `cache_handler` or `cache_path` to choose another place.

* **Return type:**
  `SpotifyOAuth`

### sung.util.model_field_descriptions(model)

The `{field_name: description}` of a pydantic model (blank ones skipped).

```pycon
>>> from pydantic import BaseModel, Field
>>> class M(BaseModel):
...     a: int = Field(0, description=" the a ")
...     b: int = 0
>>> model_field_descriptions(M)
{'a': 'the a'}
```

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str), [`str`](https://docs.python.org/3/builtins/stdtypes.html#str)]

### sung.util.move_columns_to_back(df, columns, `*`, allow_excess=True)

Returns a copy of df with given columns in the back, in the order given.

* **Parameters:**
  * **modify** ( *- df - the DataFrame to*)
  * **back** ( *- columns - the columns to move to the*)
  * **DataFrame** ( *- allow_excess - whether to allow columns not in the*)
* **Return type:**
  `DataFrame`
* **Returns:**
  The modified DataFrame.

### sung.util.move_columns_to_front(df, columns, `*`, allow_excess=True)

Returns a copy of df with given columns in the front, in the order given.

* **Parameters:**
  * **modify** ( *- df - the DataFrame to*)
  * **front** ( *- columns - the columns to move to the*)
  * **DataFrame** ( *- allow_excess - whether to allow columns not in the*)
* **Return type:**
  `DataFrame`
* **Returns:**
  The modified DataFrame.

### sung.util.strip_values(d)

Return a new dictionary with all string values stripped.

* **Return type:**
  [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict)


# ai-agents.html.md

# For AI agents

`sung` ships artifacts for coding agents alongside its code. This page lists
them, says where each lives in the repository, and points at the
machine-readable copies of this documentation.

## Skills

Skills are folders holding a `SKILL.md` (the [Agent Skills](https://agentskills.io) format): a description that tells an agent when to use it and a body with the procedure. Install one into your agent with `gh skill` (any host: `--agent claude-code`, `copilot`, `cursor`, `codex`, `gemini`), or use the copy bundled in the wheel.

### `sung-playlist`

Create a Spotify playlist from a list of song names using the sung package. Use when the user asks to make/build/create a Spotify playlist from a list of songs (with or without artist names), wants to bulk-import songs into Spotify, or pastes a song list and asks for a playlist. Triggers on “make a playlist”, “create a Spotify playlist with these songs”, “turn this list into a playlist”.

```bash
gh skill install thorwhalen/sung sung-playlist --agent claude-code
```

Source: [`sung/data/skills/sung-playlist`](https://github.com/thorwhalen/sung/tree/HEAD/sung/data/skills/sung-playlist) (bundled with the pip package).

The bundled skills are also on disk after `pip install sung`, under the package’s `data/skills/` directory; link them into an agent without network access with `skill link-skills <that directory>`.

## Machine-readable documentation

This site publishes the same documentation in forms that fit an agent’s context window:

- [`llms.txt`](https://thorwhalen.github.io/sung/llms.txt): an index of every page with a one-line description ([llms.txt](https://llmstxt.org) format)
- [`sung.md`](https://thorwhalen.github.io/sung/sung.md): the whole documentation as one Markdown file
- `<page>.html.md`: a rendered Markdown twin of every page, advertised from each page’s `<head>` with `<link rel="alternate" type="text/markdown">`
- [`objects.inv`](https://thorwhalen.github.io/sung/objects.inv): the Sphinx inventory: a symbol-to-URL index (`sphobjinv convert plain objects.inv -`)


# about-this-build.html.md

# About this build

This documentation was built on **2026-12-24 08:33 UTC** from commit 6229fdb on branch main, for **sung 0.0.38** (from pyproject.toml).

#### WARNING
The documentation and the package may be misaligned:

- The documented version (0.0.38) is ahead of the latest release on PyPI (0.0.37): these docs describe unreleased code.

## Source

|                     |                                          |
|---------------------|------------------------------------------|
| Commit              | 6229fdb5852b4be5f68d9ac9e06bcc45332b5125 |
| Branch              | main                                     |
| Tags at this commit | 0.0.38                                   |
| Working tree        | clean                                    |
| Remote              | https://github.com/thorwhalen/sung       |

## Continuous integration

|              |                                                                               |
|--------------|-------------------------------------------------------------------------------|
| Repository   | thorwhalen/sung                                                               |
| Run          | 51546212580                                                                   |
| Ref          | refs/heads/main                                                               |
| Event commit | b84c12543538f0c01727df1c0e718a328d2f49ad (in the history of the built commit) |

## Tools

|          |         |
|----------|---------|
| epythet  | 0.2.32  |
| Sphinx   | 9.1.1   |
| docutils | 0.22.4  |
| Python   | 3.12.16 |

## Configuration as resolved

|               |                                  |
|---------------|----------------------------------|
| theme         | auto (Sphinx theme furo)         |
| accent        | #006885                          |
| api_generator | autosummary                      |
| ignore        | tests/, scrap/, examples/, misc/ |
| agent_outputs | true                             |
| aggregates    | md                               |
| ai_artifacts  | true                             |

## Package on PyPI

Latest release: 0.0.37, older than the documented version (0.0.38).

## Reproduce

```bash
git clone https://github.com/thorwhalen/sung && cd sung
git checkout 6229fdb5852b4be5f68d9ac9e06bcc45332b5125
pip install "epythet==0.2.32"
epythet quickstart . --ignore tests/ scrap/ examples/ misc/
```

The same data, for machines: build_info.json (schema version 1).


