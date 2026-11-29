# ROSES RUSSIA

A minimal Telegram bot with one download button.

## Render settings

- Build command: `pip install -r requirements.txt`
- Start command: `uvicorn app:app --host 0.0.0.0 --port $PORT`
- Environment variable: `BOT_TOKEN` = your Telegram bot token

Render provides `RENDER_EXTERNAL_URL` automatically.

## APK file

Place the supplied APK at:

`assets/ROSE_RUSSIA-912348.apk`

The download endpoint serves that file. Keep the APK in the repository or another persistent file host.
GitHub blocks regular files larger than 100 MB. This project's APK is about 129 MB, so it cannot be committed as one normal GitHub file; it must be hosted externally or added using Git LFS / another file host.
