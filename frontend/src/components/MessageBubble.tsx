import type { Message } from "../types/chat.ts";

interface Props {
  message: Message;
}

const MessageBubble = ({ message }: Props) => {
  const isUser = message.role === "user";

  return (
    <div
      style={{
        display: "flex",
        justifyContent: isUser ? "flex-end" : "flex-start",
        marginBottom: "10px",
      }}
    >
      <div
        style={{
          padding: "10px 15px",
          borderRadius: "15px",
          maxWidth: "60%",
          backgroundColor: isUser ? "#4f46e5" : "#e5e7eb",
          color: isUser ? "white" : "black",
        }}
      >
        {message.content}
      </div>
    </div>
  );
};

export default MessageBubble;