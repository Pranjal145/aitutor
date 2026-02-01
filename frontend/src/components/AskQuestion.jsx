import { useState } from "react";
import API from "../api/api";

const AskQuestion = () => {
  const [question, setQuestion] = useState("");
  const [answer, setAnswer] = useState("");
  const [loading, setLoading] = useState(false);

  const askQuestion = async () => {
    if (!question) return;

    setLoading(true);
    setAnswer("");

    try {
      const res = await API.post("/ask", { question });
      setAnswer(res.data.answer);
    } catch {
      setAnswer("Failed to get answer");
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="bg-white shadow p-4 rounded">
      <input
        type="text"
        placeholder="Ask a question"
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        className="w-full border p-2 mb-3 rounded"
      />

      <button
        onClick={askQuestion}
        disabled={loading}
        className="px-4 py-2 bg-green-600 text-white rounded disabled:opacity-50"
      >
        {loading ? "Thinking..." : "Ask"}
      </button>

      {answer && (
        <div className="mt-4">
          <h4 className="font-semibold mb-1">Answer</h4>
          <p className="text-sm leading-relaxed">{answer}</p>
        </div>
      )}
    </div>
  );
};

export default AskQuestion;
