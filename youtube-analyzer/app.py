from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import requests

app = FastAPI()

# Tambahkan CORS biar frontend (Next.js) bisa akses API ini
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Bisa diganti jadi ["http://127.0.0.1:3000"] kalau mau lebih ketat
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# API Key YouTube
API_KEY = "AIzaSyAx0ikDVA9RrdcsC2vnw9JMimWUbk_25r4"
YOUTUBE_API_URL = "https://www.googleapis.com/youtube/v3/videos"


@app.get("/api/trending")
def get_trending_videos(regionCode: str = "ID"):
    """Ambil video trending dari YouTube API"""
    params = {
        "part": "snippet,statistics",
        "chart": "mostPopular",
        "regionCode": regionCode,
        "maxResults": 10,
        "key": API_KEY
    }

    response = requests.get(YOUTUBE_API_URL, params=params)
    data = response.json()

    # Debug: print supaya tau kalau ada error dari YouTube API
    print("DEBUG API RESPONSE:", data)

    videos = []
    for item in data.get("items", []):
        video_id = item.get("id", "")
        snippet = item.get("snippet", {})
        stats = item.get("statistics", {})

        videos.append({
            "title": snippet.get("title"),
            "channel": snippet.get("channelTitle"),
            "views": stats.get("viewCount", "0"),
            "thumbnail": snippet.get("thumbnails", {}).get("medium", {}).get("url"),
            "url": f"https://www.youtube.com/watch?v={video_id}"
        })

    return {"videos": videos}


@app.get("/")
def home():
    return {"message": "Hello, FastAPI 🚀"}
