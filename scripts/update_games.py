import json
import urllib.error
import urllib.request
from pathlib import Path


OWNER = "Bugandang"
TOPIC = "dima-iu-game"
OUTPUT = Path(__file__).resolve().parents[1] / "games.json"


def fetch_repositories():
    repositories = []
    page = 1
    while True:
        url = (
            f"https://api.github.com/users/{OWNER}/repos"
            f"?type=owner&per_page=100&page={page}"
        )
        request = urllib.request.Request(
            url,
            headers={
                "Accept": "application/vnd.github+json",
                "User-Agent": "Dima-IU-Games-catalog",
            },
        )
        try:
            with urllib.request.urlopen(request, timeout=30) as response:
                batch = json.load(response)
        except (urllib.error.URLError, json.JSONDecodeError) as error:
            raise RuntimeError(f"Could not retrieve GitHub repositories: {error}") from error

        if not isinstance(batch, list):
            raise RuntimeError("GitHub returned an unexpected repository list.")
        repositories.extend(batch)
        if len(batch) < 100:
            return repositories
        page += 1


def build_games(repositories):
    games = []
    for repository in repositories:
        if repository.get("archived") or TOPIC not in repository.get("topics", []):
            continue
        if repository.get("owner", {}).get("login", "").casefold() != OWNER.casefold():
            continue

        homepage = repository.get("homepage") or ""
        if not homepage.startswith("https://"):
            homepage = ""
        games.append(
            {
                "name": repository.get("description") or repository["name"],
                "description": repository.get("description") or "",
                "repository": repository["html_url"],
                "play": homepage,
            }
        )

    games.sort(key=lambda game: game["name"].casefold())
    return games


def main():
    games = build_games(fetch_repositories())
    OUTPUT.write_text(
        json.dumps(games, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )
    print(f"Updated {OUTPUT.name} with {len(games)} game repositories.")


if __name__ == "__main__":
    main()
