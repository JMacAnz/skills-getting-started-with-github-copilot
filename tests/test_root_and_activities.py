from src.app import activities


def test_root_redirects_to_static_index(client):
    response = client.get("/", follow_redirects=False)

    assert response.status_code == 307
    assert response.headers["location"] == "/static/index.html"


def test_get_activities_returns_seeded_activity_data(client):
    response = client.get("/activities")

    assert response.status_code == 200
    payload = response.json()
    assert payload
    assert set(payload) == set(activities)

    chess_club = payload["Chess Club"]
    assert chess_club["description"] == activities["Chess Club"]["description"]
    assert chess_club["schedule"] == activities["Chess Club"]["schedule"]
    assert chess_club["max_participants"] == activities["Chess Club"]["max_participants"]
    assert chess_club["participants"] == activities["Chess Club"]["participants"]
