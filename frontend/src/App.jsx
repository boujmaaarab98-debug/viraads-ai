import { useState } from "react";

export default function App() {
 const [form, setForm] = useState({
  product_name: "",
  category: "",
  product_use: "",
  target_market: "",
  language: ""
});
  const [result, setResult] = useState("");
  const [loading, setLoading] = useState(false);
  const [image, setImage] = useState(null);
  const handleChange = (e) => {
    setForm({ ...form, [e.target.name]: e.target.value });
  };
const generateImage = async (prompt) => {
  const res = await fetch("http://127.0.0.1:8000/generate-image", {
    method: "POST",
    headers: {
      "Content-Type": "application/json",
    },
    body: JSON.stringify({ prompt }),
  });

  const data = await res.json();
  return data.image;
};
  const generateScript = async () => {
  setLoading(true);
  setResult("");

  try {
    const res = await fetch("http://127.0.0.1:8000/generate-script", {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify(form),
    });

    const data = await res.json();

    console.log(data);

    if (data.script) {
      setResult(data.script);
      const img = await generateImage("Moroccan woman holding a supplement product, modern kitchen, cinematic lighting, vertical ad");
      setImage(img);
    } else if (data.error) {
      setResult(data.error);
    } else {
      setResult(JSON.stringify(data, null, 2));
    }

  } catch (error) {
    setResult("Frontend Error: " + error.message);
  }

  setLoading(false);
};

  return (
    <div style={styles.page}>
      <h1>🚀 ViraAds AI</h1>
      <p>Create Winning Ad Scripts Automatically</p>

      <input name="product_name" placeholder="Product Name" onChange={handleChange} style={styles.input} />
      <input name="category" placeholder="Category (supplement, beauty...)" onChange={handleChange} style={styles.input} />
      <input name="product_use" placeholder="What does it solve?" onChange={handleChange} style={styles.input} />
      <input name="target_market" placeholder="Target Market" onChange={handleChange} style={styles.input} />
      <input name="language" placeholder="Language" onChange={handleChange} style={styles.input} />

      <button onClick={generateScript} style={styles.button}>
        {loading ? "Generating..." : "Generate Script"}
      </button>

      <pre style={styles.result}>{result}</pre>

{image && (
  <img
    src={`data:image/png;base64,${image}`}
    style={{ width: "300px", marginTop: "20px", borderRadius: "12px" }}
  />
)}
</div>
);
}

const styles = {
  page: {
    background: "#081226",
    minHeight: "100vh",
    color: "white",
    padding: "40px",
    fontFamily: "Arial",
  },
  input: {
    display: "block",
    width: "100%",
    maxWidth: "500px",
    padding: "14px",
    marginBottom: "15px",
    borderRadius: "10px",
    border: "none",
    fontSize: "16px",
  },
  button: {
    padding: "14px 30px",
    borderRadius: "10px",
    border: "none",
    background: "#00c896",
    color: "white",
    fontWeight: "bold",
    cursor: "pointer",
  },
  result: {
    marginTop: "30px",
    background: "#13213c",
    padding: "20px",
    borderRadius: "12px",
    whiteSpace: "pre-wrap",
    fontSize: "16px",
  },
};