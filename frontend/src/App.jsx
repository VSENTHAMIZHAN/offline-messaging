import { useEffect, useState } from "react";
import { sendMessage, receiveMessages, deleteMessage } from "./api";

export default function App() {
  const [device, setDevice] = useState("");
  const [receiver, setReceiver] = useState("");
  const [text, setText] = useState("");
  const [ttl, setTtl] = useState(10);
  const [messages, setMessages] = useState([]);

  useEffect(() => {
    if (!device) return;

    const interval = setInterval(async () => {
      const msgs = await receiveMessages(device);
      setMessages(msgs);

      msgs.forEach((m) => {
        const remaining =
          m[3] * 1000 - Date.now();

        setTimeout(() => {
          deleteMessage(m[0]);
        }, remaining);
      });
    }, 1000);

    return () => clearInterval(interval);
  }, [device]);

  const send = async () => {
    await sendMessage({
      sender: device,
      receiver,
      payload: text,
      ttl,
    });

    setText("");
  };

  return (
    <div style={{ padding: 20 }}>
      <h2>OFFGRID – Device</h2>

      <input
        placeholder="Your Device ID (A or B)"
        value={device}
        onChange={(e) => setDevice(e.target.value)}
      />

      <br /><br />

      <input
        placeholder="Receiver Device ID"
        value={receiver}
        onChange={(e) => setReceiver(e.target.value)}
      />

      <input
        placeholder="Message"
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <input
        type="number"
        value={ttl}
        onChange={(e) => setTtl(e.target.value)}
      />

      <button onClick={send}>Send</button>

      <h3>Received Messages</h3>
      <ul>
        {messages.map((m) => (
          <li key={m[0]}>
            From {m[1]}: {m[2]}
          </li>
        ))}
      </ul>
    </div>
  );
}
