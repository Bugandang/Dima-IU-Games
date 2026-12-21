# Dima-IU-Games

A searchable list of Dima's games. The static page is published with GitHub Pages.

The scheduled GitHub Actions workflow runs every six hours, finds non-archived repositories owned by `Bugandang` with the `dima-iu-game` topic, and updates `games.json`. Add that topic to a new game repository for it to appear automatically.

Run the catalog updater locally with:

```powershell
python scripts/update_games.py
```

## Выбор игр

У каждой игры на странице каталога есть сердечко 🤍 (лайк) и кнопки «🌍 Опубликовать» и «🔒 Только GitHub». Отмеченные игры поднимаются наверх. Как только что-то отмечено, внизу появляется кнопка сохранения.

Кнопка **💾 Сохранить на GitHub** записывает выбор в `choices.json` в этом репозитории. Для этого один раз нужен ключ доступа GitHub (fine-grained token с правом *Contents: Read and write* только на этот репозиторий). Ключ хранится только в браузере.

Кнопка **📋 Список для публикации** показывает готовый список игр со ссылками, который можно скопировать.
