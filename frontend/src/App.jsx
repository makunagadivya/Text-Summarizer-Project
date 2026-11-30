import { useState, useEffect, useRef } from "react";
import "./App.css";

const SAMPLE = `The city council voted on Tuesday to approve a new public transport plan that will add twelve bus routes and extend metro service to the eastern suburbs. Officials said the project will cost about 400 million dollars and should be completed within four years. Supporters argued that it will cut commute times and reduce traffic, while critics raised concerns about the cost and the disruption caused by construction. The mayor said the council will publish a detailed timeline next month and hold public meetings in each affected neighborhood to collect feedback from residents.`;

function Starfield() {
  const ref = useRef(null);

  useEffect(() => {
    const canvas = ref.current;
    const ctx = canvas.getContext("2d");
    let w = 0, h = 0, raf = 0, stars = [], shooting = null;

    const resize = () => {
      w = canvas.width = window.innerWidth;
      h = canvas.height = window.innerHeight;
      const count = Math.min(260, Math.floor((w * h) / 6000));
      stars = Array.from({ length: count }, () => ({
        x: Math.random() * w,
        y: Math.random() * h,
        r: Math.random() * 1.4 + 0.2,
        t: Math.random() * Math.PI * 2,
        s: Math.random() * 0.02 + 0.005,
        d: Math.random() * 0.15 + 0.02,
      }));
    };

    const draw = () => {
      ctx.clearRect(0, 0, w, h);
      ctx.fillStyle = "#ffffff";
      for (const s of stars) {
        s.t += s.s;
        s.y += s.d * 0.3;
        if (s.y > h) { s.y = 0; s.x = Math.random() * w; }
        ctx.globalAlpha = 0.35 + 0.65 * Math.abs(Math.sin(s.t));
        ctx.beginPath();
        ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
        ctx.fill();
      }

      if (!shooting && Math.random() < 0.006) {
        shooting = { x: Math.random() * w * 0.8, y: Math.random() * h * 0.4, life: 0 };
      }
      if (shooting) {
        shooting.x += 9;
        shooting.y += 4.5;
        shooting.life += 1;
        const g = ctx.createLinearGradient(shooting.x, shooting.y, shooting.x - 90, shooting.y - 45);
        g.addColorStop(0, "rgba(255,255,255,1)");
        g.addColorStop(1, "rgba(255,255,255,0)");
        ctx.globalAlpha = 1;
        ctx.strokeStyle = g;
        ctx.lineWidth = 2;
        ctx.beginPath();
        ctx.moveTo(shooting.x, shooting.y);
        ctx.lineTo(shooting.x - 90, shooting.y - 45);
        ctx.stroke();
        if (shooting.life > 70) shooting = null;
      }
      raf = requestAnimationFrame(draw);
    };

    resize();
    window.addEventListener("resize", resize);
    draw();
    return () => {
      cancelAnimationFrame(raf);
      window.removeEventListener("resize", resize);
    };
  }, []);

  return <canvas ref={ref} className="stars" />;
}

export default function App() {
  const [text, setText] = useState("");
  const [length, setLength] = useState(100);
  const [summary, setSummary] = useState("");
  const [shown, setShown] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [copied, setCopied] = useState(false);
  const [history, setHistory] = useState(() => {
    try { return JSON.parse(localStorage.getItem("history") || "[]"); }
    catch { return []; }
  });

  const words = text.trim() ? text.trim().split(/\s+/).length : 0;
  const summaryWords = summary ? summary.trim().split(/\s+/).length : 0;
  const reduced = words ? Math.max(0, Math.round((1 - summaryWords / words) * 100)) : 0;

  useEffect(() => {
    localStorage.setItem("history", JSON.stringify(history));
  }, [history]);

  useEffect(() => {
    if (!summary) { setShown(""); return; }
    let i = 0;
    const id = setInterval(() => {
      i += 2;
      setShown(summary.slice(0, i));
      if (i >= summary.length) clearInterval(id);
    }, 15);
    return () => clearInterval(id);
  }, [summary]);

  async function handleSummarize() {
    setError(""); setSummary(""); setLoading(true);
    try {
      const res = await fetch("/api/summarize", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ text, max_len: length }),
      });
      const data = await res.json();
      if (!res.ok) throw new Error(data.detail || "Something went wrong");
      setSummary(data.summary);
      setHistory((h) =>
        [{ id: Date.now(), summary: data.summary, preview: text.slice(0, 60) }, ...h].slice(0, 5)
      );
    } catch (e) {
      setError(e.message);
    } finally {
      setLoading(false);
    }
  }

  function copy() {
    navigator.clipboard.writeText(summary);
    setCopied(true);
    setTimeout(() => setCopied(false), 1500);
  }

  return (
    <div className="space">
      <Starfield />
      <div className="planet" />
      <div className="planet2" />

      <div className="page">
        <header className="hero">
          <span className="badge">🪐 Fine-tuned T5 transformer · NLP</span>
          <h1>Cosmic Summarizer</h1>
          <p>Drop in a long article. Get the essence back at light speed.</p>
        </header>

        <section className="card">
          <div className="row">
            <h2>🌌 Your transmission</h2>
            <button className="ghost" onClick={() => setText(SAMPLE)}>Try sample</button>
          </div>

          <textarea
            value={text}
            onChange={(e) => setText(e.target.value)}
            placeholder="Paste at least 50 words of a news article..."
          />

          <div className="row meta">
            <span className={words < 50 ? "warn" : "ok"}>
              {words} words {words < 50 && "(min 50)"}
            </span>
            <label>
              Length {length}
              <input type="range" min="40" max="200" value={length}
                     onChange={(e) => setLength(Number(e.target.value))} />
            </label>
          </div>

          <button className="primary" disabled={loading || words < 50} onClick={handleSummarize}>
            {loading ? <span className="spinner" /> : "🚀 Launch summary"}
          </button>
          {error && <p className="error">{error}</p>}

          {(loading || summary) && (
            <div className="result">
              <div className="row">
                <h2>✨ Summary</h2>
                {summary && (
                  <button className="ghost" onClick={copy}>
                    {copied ? "✅ Copied" : "📋 Copy"}
                  </button>
                )}
              </div>
              {loading && <div className="skeleton"><div /><div /><div /></div>}
              {summary && (
                <>
                  <p className="summary">{shown}</p>
                  <div className="stats">
                    <span>📄 {words} words in</span>
                    <span>✂️ {summaryWords} words out</span>
                    <span>📉 {reduced}% shorter</span>
                  </div>
                </>
              )}
            </div>
          )}
        </section>

        {history.length > 0 && (
          <section className="card small">
            <div className="row">
              <h2>🛰️ Recent missions</h2>
              <button className="ghost" onClick={() => setHistory([])}>Clear</button>
            </div>
            {history.map((h) => (
              <button key={h.id} className="chip" onClick={() => setSummary(h.summary)}>
                <b>{h.preview}…</b>
                <span>{h.summary}</span>
              </button>
            ))}
          </section>
        )}

        <footer>Built with React · FastAPI · Hugging Face T5</footer>
      </div>
    </div>
  );
}