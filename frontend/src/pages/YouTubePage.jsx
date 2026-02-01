import YouTubeUpload from "../components/YouTubeUpload";
import AskQuestion from "../components/AskQuestion";

const YouTubePage = () => {
  return (
    <div className="max-w-3xl mx-auto p-6">
      <h2 className="text-2xl font-semibold mb-4">YouTube Video Assistant</h2>

      <YouTubeUpload />

      <div className="mt-6">
        <AskQuestion />
      </div>
    </div>
  );
};

export default YouTubePage;
