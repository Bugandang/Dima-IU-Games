# Dima-IU-Games

A searchable list of Dima's games. The static page is published with GitHub Pages.

The scheduled GitHub Actions workflow runs every six hours, finds non-archived repositories owned by `Bugandang` with the `dima-iu-game` topic, and updates `games.json`. Add that topic to a new game repository for it to appear automatically.

Run the catalog updater locally with:

```powershell
python scripts/update_games.py
```
