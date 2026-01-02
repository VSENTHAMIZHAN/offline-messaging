export async function sendMessage(payload) {
  await fetch("http://127.0.0.1:5000/send", {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(payload),
  });
}

export async function receiveMessages(device) {
  const res = await fetch(
    `http://127.0.0.1:5000/receive?device=${device}`
  );
  return res.json();
}

export async function deleteMessage(id) {
  await fetch(`http://127.0.0.1:5000/delete/${id}`, {
    method: "DELETE",
  });
}
