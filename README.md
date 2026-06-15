# Penny Portfolio

Flet web portfolio app.

## Run locally

```powershell
.\.venv\Scripts\python.exe Portfolio_Clean.py
```

Open:

```text
http://localhost:8550
```

## Keep it online when your computer is closed

The `*.lhr.life` link is a temporary localhost tunnel. It only works while this computer is running the Flet app and the tunnel.

To keep the portfolio online, deploy it to a web host:

1. Upload this folder to a GitHub repository.
2. Go to Render.
3. Create a new Web Service from that GitHub repository.
4. Use these settings:

```text
Build command: pip install -r requirements.txt
Start command: python Portfolio_Clean.py
```

Render will set the `PORT` automatically. The app already reads that value in `Portfolio_Clean.py`.
