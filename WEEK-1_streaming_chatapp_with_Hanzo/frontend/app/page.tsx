"use client";

import { useEffect, useRef, useState } from "react";
import Markdown from "react-markdown";

type Role = "user" | "assistant";
type ChatMessage = { id: string; role: Role; content: string };
type ApiMessage = Pick<ChatMessage, "role" | "content">;
type ModelId = (typeof MODEL_OPTIONS)[number]["id"];

const API = process.env.NEXT_PUBLIC_API_BASE_URL ?? "";
const MODEL_OPTIONS = [
  { id: "enso-auto", label: "Enso Auto" },
  { id: "zen6", label: "Zen 6" },
] as const;

function createMessage(role: Role, content: string): ChatMessage {
  // Give each bubble a stable browser-side identity.
  return { id: crypto.randomUUID(), role, content };
}


export default function Home() {
  const [messages, setMessages] = useState<ChatMessage[]>([]);
  const [input, setInput] = useState("");
  const [model, setModel] = useState<ModelId>("enso-auto");
  const [isStreaming, setIsStreaming] = useState(false);
  const [error, setError] = useState("");
  const controllerRef = useRef<AbortController | null>(null);
  const messageListRef = useRef<HTMLDivElement>(null);

  async function streamAssistant(
    conversation: ApiMessage[],
    assistantId: string,
  ) {
    // Open one cancellable stream for the selected conversation.
    const controller = new AbortController();
    controllerRef.current = controller;
    setError("");
    setIsStreaming(true);
    let assistantText = "";

    try {
      const response = await fetch(`${API}/api/chat/stream`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ model, messages: conversation }),
        signal: controller.signal,
      });


      if (!response.ok) {
        const data = await response.json();
        throw new Error(data.detail ?? `Request failed with ${response.status}.`);
      }
      if (!response.body) throw new Error("The response has no readable stream.");

      const reader = response.body.getReader();
      const decoder = new TextDecoder();
      while (true) {
        const { value, done } = await reader.read();
        if (done) break;
        assistantText += decoder.decode(value, { stream: true });
        setMessages((current) =>
          current.map((message) =>
            message.id === assistantId
              ? { ...message, content: assistantText }
              : message,
          ),
        );
      }
      assistantText += decoder.decode();

      setMessages((current) =>
        current.map((message) =>
          message.id === assistantId
            ? { ...message, content: assistantText }
            : message
        )
      );
      if (!assistantText.trim()) throw new Error("Hanzo returned no text.");


    } catch (caughtError) {
      if (!(caughtError instanceof DOMException && caughtError.name === "AbortError")) {
        const message = caughtError instanceof Error ? caughtError.message : "Request failed.";
        setError(message);
        if (!assistantText) {
          setMessages((current) =>
            current.map((item) =>
              item.id === assistantId
                ? { ...item, content: "I could not complete that request." }
                : item,
            ),
          );
        }
      }
    } finally {
      controllerRef.current = null;
      setIsStreaming(false);
    }
  }

  async function sendMessage() {
    const content = input.trim();
    if (!content || isStreaming) return;

    const userMessage = createMessage("user", content);
    const assistantMessage = createMessage("assistant", "");
    const conversation = [...messages, userMessage];
    setMessages([...conversation, assistantMessage]);
    setInput("");

    await streamAssistant(
      conversation.map(({ role, content: text }) => ({ role, content: text })),
      assistantMessage.id,
    );
  }

  function stopGeneration() {
    // End the active request without removing received text.
    controllerRef.current?.abort();
  }


  useEffect(() => {
    messageListRef.current?.scrollTo({
      top: messageListRef.current.scrollHeight,
      behavior: "smooth",
    });
  }, [messages]);

  return (
    <main className="page-shell">
      <section className="chat-panel" aria-label="Hanzo Streaming Chat">
        <header className="chat-header">
          <div>
            <p className="eyebrow">Hanzo AI</p>
            <h1>Streaming Chat</h1>
            <p className="subtitle">Next.js frontend with a FastAPI backend.</p>
          </div>
          <label className="model-picker">
            <span>Model</span>
            <select
              value={model}
              disabled={isStreaming}
              onChange={(event) => setModel(event.target.value as ModelId)}
            >
              {MODEL_OPTIONS.map((option) => (
                <option key={option.id} value={option.id}>{option.label}</option>
              ))}
            </select>
          </label>
        </header>


        <div ref={messageListRef} className="message-list" aria-live="polite">
          {messages.length === 0 ? (

            <div className="empty-state">
              <h2>What can I help you with?</h2>
              <p>
                Explore ideas, solve problems, write code, or learn something new.
              </p>

              <div className="suggestion-grid">
                {[
                  "Explain machine learning in simple terms",
                  "Help me debug a Python application",
                  "Write a REST API using FastAPI",
                  "Explain how AI streaming works",
                ].map((prompt) => (
                  <button
                    key={prompt}
                    type="button"
                    className="suggestion-card"
                    disabled={isStreaming}
                    onClick={() => setInput(prompt)}
                  >
                    <span>{prompt}</span>
                    <span aria-hidden="true">↗</span>
                  </button>
                ))}
              </div>
            </div>

          ) : messages.map((message) => (
            <article key={message.id} className={`message ${message.role}`}>
              <p className="message-role">
                {message.role === "user" ? "You" : "Hanzo"}
              </p>
              <div className="message-content">
                {message.role === "assistant" ? (
                  <Markdown>{message.content || "Thinking..."}</Markdown>
                ) : <p>{message.content}</p>}
              </div>
            </article>
          ))}
        </div>
        {error ? <p className="error-banner">{error}</p> : null}


        <form className="composer" onSubmit={(event) => {
          event.preventDefault();
          void sendMessage();
        }}>
          <textarea
            value={input}
            disabled={isStreaming}
            placeholder="Message Hanzo..."
            rows={3}
            onChange={(event) => setInput(event.target.value)}
          />
          <div className="composer-actions">
            <p>Enter a prompt, then choose Send.</p>
            <div className="button-row">
              {isStreaming ? (
                <button className="secondary-button" type="button" onClick={stopGeneration}>
                  Stop
                </button>
              ) : null}
              <button className="primary-button" type="submit" disabled={!input.trim() || isStreaming}>
                {isStreaming ? "Streaming..." : "Send"}
              </button>
            </div>
          </div>
        </form>
      </section>
    </main>
  );
}


