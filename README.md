# ytdownloader

CLI-утилита для скачивания видео с YouTube в формате MP4.

Видео автоматически перекодируется в H.264 + AAC, что гарантирует воспроизведение в любом плеере (QuickTime, VLC, и т.д.), поскольку YouTube часто отдаёт видео в VP9/Opus, которые поддерживаются не везде.

## Требования

- Python 3.12+
- [uv](https://docs.astral.sh/uv/) — менеджер пакетов
- [ffmpeg](https://ffmpeg.org/) — для объединения и перекодирования потоков

### Установка ffmpeg

```bash
# macOS
brew install ffmpeg

# Ubuntu / Debian
sudo apt install ffmpeg

# Windows
# Скачайте с https://ffmpeg.org/download.html и добавьте в PATH
```

## Установка

```bash
git clone <repo-url>
cd ytdownloader
uv sync
```

## Использование

```bash
uv run ytdownloader <URL>
```

Где `<URL>` — ссылка на YouTube-видео. Поддерживаются форматы:

- `https://www.youtube.com/watch?v=VIDEO_ID`
- `https://youtu.be/VIDEO_ID`
- `https://www.youtube.com/embed/VIDEO_ID`
- `https://www.youtube.com/shorts/VIDEO_ID`

### Выбор директории для сохранения

По умолчанию файл сохраняется в текущую директорию. Можно указать другую:

```bash
uv run ytdownloader <URL> -o ~/Videos
```

### Пример работы

```
$ uv run ytdownloader https://www.youtube.com/watch?v=dQw4w9WgXcQ

Получение информации о видео...

  Название: Rick Astley - Never Gonna Give You Up
  Длительность: 3:33

  Доступные варианты качества:
    1. 1080p (avc1, 150.2 MB)
    2. 720p (avc1, 85.4 MB)
    3. 480p (avc1, 42.1 MB)

  Выберите качество [1]:

  Загрузка: 1080p (avc1)...
  ██████████████████████████████ 100%

  Готово! Сохранено: Rick Astley - Never Gonna Give You Up.mp4 (150.2 MB)
  Путь: /Users/user/Rick Astley - Never Gonna Give You Up.mp4
```

## Разработка

```bash
# Запуск тестов
uv run pytest tests/ -v
```
