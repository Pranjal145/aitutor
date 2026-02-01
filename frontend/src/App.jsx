import { BrowserRouter, Routes, Route, Link } from "react-router-dom";
import DocumentPage from "./pages/DocumentPage";
import YouTubePage from "./pages/YouTubePage";

function App() {
  return (
    <BrowserRouter>
      <nav className="bg-gray-900 text-white px-6 py-4 flex gap-6">
        <Link to="/document" className="hover:underline">
          Document
        </Link>
        <Link to="/youtube" className="hover:underline">
          YouTube
        </Link>
      </nav>

      <Routes>
        <Route path="/document" element={<DocumentPage />} />
        <Route path="/youtube" element={<YouTubePage />} />
        <Route path="*" element={<DocumentPage />} />
      </Routes>
    </BrowserRouter>
  );
}

export default App;
