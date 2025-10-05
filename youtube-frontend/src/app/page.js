"use client";
import { useEffect, useState } from "react";

export default function Home() {
  const [videos, setVideos] = useState([]);

  useEffect(() => {
    fetch("http://127.0.0.1:8000/api/trending?regionCode=ID")
      .then((res) => res.json())
      .then((data) => setVideos(data.videos || []));
  }, []);

  return (
    <main className="p-6">
      <h1 className="text-2xl font-bold mb-4">Trending YouTube</h1>
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        {videos.map((v, i) => (
          <a
            key={i}
            href={v.url}
            target="_blank"
            className="border p-4 rounded-lg shadow hover:shadow-lg transition"
          >
            <img src={v.thumbnail} alt={v.title} className="rounded mb-2" />
            <h2 className="font-semibold">{v.title}</h2>
            <p className="text-sm text-gray-600">{v.channel}</p>
            <p className="text-sm">{v.views} views</p>
          </a>
        ))}
      </div>
    </main>
  );
}
