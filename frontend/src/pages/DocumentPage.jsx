import DocumentUpload from "../components/DocumentUpload";
import AskQuestion from "../components/AskQuestion";

const DocumentPage = () => {
  return (
    <div className="max-w-3xl mx-auto p-6">
      <h2 className="text-2xl font-semibold mb-4">Document Assistant</h2>

      <DocumentUpload />

      <div className="mt-6">
        <AskQuestion />
      </div>
    </div>
  );
};

export default DocumentPage;
