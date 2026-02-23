import { useState, useRef, useEffect } from "react";
import { sendMessage } from "../services/api";
import type { Message } from "../types/chat.ts";
import MessageBubble from "./MessageBubble";
import ChatInput from "./ChatInput";

const ChatWindow = () => {
  const [messages, setMessages] = useState<Message[]>([]);
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef<HTMLDivElement>(null);

  const handleSend = async (text: string) => {
    const userMessage: Message = { role: "user", content: text };

    setMessages((prev) => [...prev, userMessage]);
    setLoading(true);

    try {
      const response = await sendMessage(text);

      const botMessage: Message = {
        role: "assistant",
        content: response.response,
      };

      setMessages((prev) => [...prev, botMessage]);
    } catch (error) {
        console.log(error)
      setMessages((prev) => [
        ...prev,
        { role: "assistant", content: "Error connecting to server." },
      ]);
    }

    setLoading(false);
  };

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  return (
    <div
      style={{
        width: "600px",
        margin: "40px auto",
        border: "1px solid #ddd",
        borderRadius: "10px",
        padding: "20px",
        height: "500px",
        display: "flex",
        flexDirection: "column",
      }}
    >
      <div style={{ flex: 1, overflowY: "auto" }}>
        {messages.map((msg, index) => (
          <MessageBubble key={index} message={msg} />
        ))}
        <div ref={bottomRef} />
      </div>

      <ChatInput onSend={handleSend} loading={loading} />
    </div>
  );
};

export default ChatWindow;