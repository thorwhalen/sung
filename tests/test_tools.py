"""Tests for the playlist analysis of :mod:`sung.tools`, with an in-memory client."""

import pytest

from sung import tools
from sung.base import PlaylistReader
from sung.tools import TracksAnalysis

from test_base import PLAYLIST_ID, TRACK_ID_1, TRACK_ID_2, PlaylistClient, track_meta


class DatedPlaylistClient(PlaylistClient):
    dates = {TRACK_ID_1: "2020-01-02T03:04:05Z", TRACK_ID_2: "2021-06-07T08:09:10Z"}

    def playlist_tracks(self, playlist_id, *, offset, limit):
        items = [
            {"added_at": self.dates[track_id], "track": self.metas[track_id]}
            for track_id in self.playlist
        ]
        return {"items": [*items, {"added_at": None, "track": None}]}


@pytest.fixture
def client(monkeypatch):
    metas = [track_meta(TRACK_ID_1, "One", ["A"]), track_meta(TRACK_ID_2, "Two", ["B"])]
    client = DatedPlaylistClient(metas)
    monkeypatch.setattr(tools, "get_spotify_client", lambda *_, **__: client)
    return client


def test_each_track_gets_the_date_it_was_added(client):
    df = TracksAnalysis(PlaylistReader(PLAYLIST_ID, client=client)).df
    assert df["added_at_date"].to_dict() == {
        TRACK_ID_1: "2020-01-02",
        TRACK_ID_2: "2021-06-07",
    }
    assert list(df["id"]) == [TRACK_ID_2, TRACK_ID_1]  # the latest first


def test_a_track_that_is_twice_in_the_playlist_has_two_rows(client):
    client.playlist.append(TRACK_ID_1)
    df = TracksAnalysis(PlaylistReader(PLAYLIST_ID, client=client)).df
    assert sorted(df["id"]) == sorted([TRACK_ID_1, TRACK_ID_1, TRACK_ID_2])


def test_features_scatter_plots_every_track(client):
    matplotlib = pytest.importorskip("matplotlib")
    pytest.importorskip("seaborn")
    matplotlib.use("Agg")
    from matplotlib import pyplot as plt

    analysis = TracksAnalysis(PlaylistReader(PLAYLIST_ID, client=client))
    analysis.plot_features_scatter(annotation_field="name")
    try:
        (points,) = plt.gca().collections
        assert points.get_offsets().tolist() == [[0.5, 0.5], [0.5, 0.5]]
        assert {text.get_text() for text in plt.gca().texts} == {"One", "Two"}
    finally:
        plt.close("all")
