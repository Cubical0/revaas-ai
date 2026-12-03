"use client";

import { useState } from "react";

export default function Home() {
  const [loading, setLoading] = useState(false);
  const [videoUrl, setVideoUrl] = useState("");

  const generateVideo = async () => {
    try {
      setLoading(true);

      const response = await fetch(
        "http://localhost:8001/video/generate",
        {
          method: "POST",
        }
      );

      if (!response.ok) {
        throw new Error("Failed to generate video");
      }

      const data = await response.json();

      setVideoUrl(
        `http://localhost:8001${data.video_url}?t=${Date.now()}`
      );
    } catch (error) {
      console.error(error);
      alert("Failed to generate video");
    } finally {
      setLoading(false);
    }
  };

  return (
    <main className="min-h-screen flex flex-col items-center justify-center gap-8 p-8">
      <h1 className="text-4xl font-semibold">
        Revaas AI Video
      </h1>

      <button
        onClick={generateVideo}
        disabled={loading}
        className="rounded-lg bg-black px-6 py-3 text-white disabled:opacity-50"
      >
        {loading ? "Generating..." : "Generate Video"}
      </button>

      {videoUrl && (
        <div className="w-full max-w-4xl">
          <video
            key={videoUrl}
            src={videoUrl}
            controls
            className="w-full rounded-xl"
          />
        </div>
      )}
    </main>
  );
}