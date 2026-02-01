import { useState } from "react";
import API from "../api/api";

const YouTubeUpload = () => {
  const [url, setUrl] = useState("");
  const [message, setMessage] = useState("");
  const [loading, setLoading] = useState(false);

  const uploadVideo = async () => {
    if (!url) return;

    setLoading(true);
    setMessage("");

    try {
      const res = await API.post("/youtube", { url });
      setMessage(res.data.message);
    } catch {
      setMessage("Failed to process YouTube video");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white shadow p-4 rounded">
      <input
        type="text"
        placeholder="Paste YouTube URL"
        value={url}
        onChange={(e) => setUrl(e.target.value)}
        className="w-full border p-2 mb-3 rounded"
      />

      <button
        onClick={uploadVideo}
        disabled={loading}
        className="px-4 py-2 bg-red-600 text-white rounded disabled:opacity-50"
      >
        {loading ? "Processing..." : "Process Video"}
      </button>

      {message && <p className="mt-3 text-sm">{message}</p>}
    </div>
  );
};

export default YouTubeUpload;
