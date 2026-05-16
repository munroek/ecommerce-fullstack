import { useEffect, useState } from "react";
import axios from "axios";

function App() {
  const [health, setHealth] = useState(null);
  const [error, setError] = useState(null);

  useEffect(() => {
    axios
      .get("http://localhost:8000/health")
      .then((res) => setHealth(res.data))
      .catch((err) => setError("Backend unreachable"));
  }, []);

  return (
    <div style={{ fontFamily: "monospace", padding: "2rem" }}>
      <h1>Ecommerce App</h1>
      {health && <p>✅ API Status: <strong>{health.status}</strong></p>}
      {error && <p>❌ {error}</p>}
    </div>
  );
}

export default App;