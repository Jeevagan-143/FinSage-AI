
import { useState } from "react";
import { Send, Bot, User, FileText, ShieldCheck, Sparkles } from "lucide-react";
import "./App.css";

const API_URL = import.meta.env.VITE_API_BASE_URL || "http://127.0.0.1:8000";

function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([
    {
      role: "assistant",
      answer: "Hello! I'm FinSage AI. Ask me anything about FinBase banking products, payments, credit cards, loans, or account services. I'll answer using the provided documents.",
      citations: [],
    },
  ]);
  const [loading, setLoading] = useState(false);
  const [sessionId] = useState(() => crypto.randomUUID());

  const sendMessage = async (e) => {
    e.preventDefault();
    if (!question.trim() || loading) return;

    const userQuestion = question.trim();
    setMessages((prev) => [...prev, { role: "user", answer: userQuestion }]);
    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(`${API_URL}/api/chat`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          question: userQuestion,
          session_id: sessionId,
        }),
      });

      if (!response.ok) {
        const error = await response.json();
        throw new Error(error.detail || "Unable to get a response.");
      }

      const data = await response.json();

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          answer: data.answer,
          citations: data.citations || [],
          matched: data.matched,
        },
      ]);
    } catch (error) {
      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          answer: `Error: ${error.message}. Please check whether the backend server is running.`,
          citations: [],
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header className="navbar">
        <div className="brand">
          <div className="brand-icon"><Sparkles size={23} /></div>
          <div>
            <h2>FinSage AI</h2>
            <span>Intelligent Financial Support</span>
          </div>
        </div>
        <div className="secure"><ShieldCheck size={16} /> Document-grounded AI</div>
      </header>

      <main className="main">
        <section className="hero">
          <div className="hero-label"><Sparkles size={15} /> YOUR FINANCIAL ASSISTANT</div>
          <h1>Banking questions, <span>answered smarter.</span></h1>
          <p>Ask questions about FinBase products and services. Get clear answers grounded in your official documents.</p>
        </section>

        <section className="chat-card">
          <div className="chat-heading">
            <div className="bot-avatar"><Bot size={22} /></div>
            <div>
              <h3>FinSage Assistant</h3>
              <span><i className="online-dot"></i> Ready to help</span>
            </div>
          </div>

          <div className="messages">
            {messages.map((message, index) => (
              <div className={`message-row ${message.role}`} key={index}>
                <div className="message-avatar">
                  {message.role === "assistant" ? <Bot size={18} /> : <User size={18} />}
                </div>
                <div className="message-content">
                  <div className="bubble">{message.answer}</div>

                  {message.citations?.length > 0 && (
                    <div className="citations">
                      <strong><FileText size={14} /> Sources</strong>
                      <div className="citation-list">
                        {message.citations.map((citation, i) => (
                          <span key={i}>
                            {citation.source} · Page {citation.page}
                          </span>
                        ))}
                      </div>
                    </div>
                  )}

                  {message.matched === false && (
                    <small className="not-found">No supporting document match found.</small>
                  )}
                </div>
              </div>
            ))}

            {loading && (
              <div className="message-row assistant">
                <div className="message-avatar"><Bot size={18} /></div>
                <div className="bubble typing">FinSage is thinking...</div>
              </div>
            )}
          </div>

          <form className="input-area" onSubmit={sendMessage}>
            <input
              value={question}
              onChange={(e) => setQuestion(e.target.value)}
              placeholder="Ask about fixed deposits, loans, payments..."
              disabled={loading}
            />
            <button type="submit" disabled={loading || !question.trim()}>
              <Send size={19} />
            </button>
          </form>
          <p className="input-note">FinSage AI answers using the supplied FinBase documents only.</p>
        </section>

        <section className="suggestions">
          <h4>Try asking</h4>
          <div className="suggestion-list">
            {[
              "What are the features of fixed deposits?",
              "How can I apply for a personal loan?",
              "What are the KYC requirements?",
            ].map((item) => (
              <button key={item} onClick={() => setQuestion(item)}>{item}</button>
            ))}
          </div>
        </section>
      </main>

      <footer>© 2026 FinSage AI · Powered by RAG and Gemini</footer>
    </div>
  );
}

export default App;
