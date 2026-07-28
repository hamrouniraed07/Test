# Wildsmile — AI Receptionist test page

A single self-contained HTML page that embeds your ElevenLabs Conversational AI
agent so you can test it — **by voice and by text** — in the browser.

Agent ID: `agent_9101ky9knx0qf8wtg5jgj6qeyy1h`

## Run it

The mic only works over `http://`, not by opening the file directly. Easiest way:

```bash
cd wildsmile-agent-test
python3 serve.py
```

That starts a local server and opens `http://localhost:8000` for you.

No Python? Any static server works, e.g.:

```bash
npx serve .          # Node
php -S localhost:8000  # PHP
```

Then open the printed URL and click the widget in the bottom-right corner.

## Before it connects — set the agent to PUBLIC

Passing the raw `agent-id` from a browser only works for **public** agents.
In the ElevenLabs dashboard:

1. Open your agent.
2. Go to the **Widget** (or **Deploy**) settings.
3. Enable public / allow embedding.

If you leave the agent private, the widget will fail to connect. Keeping it
private for production is fine — you'd then mint a short-lived signed URL from
your own backend instead of exposing the agent ID (see "Signed URL" below).

## Files

| File         | What it is                                             |
|--------------|--------------------------------------------------------|
| `index.html` | The branded test page with the widget embedded         |
| `serve.py`   | Tiny local server so the microphone works              |
| `README.md`  | This file                                              |

## Swapping the agent

Change the ID in `index.html` (two mentions: the `<elevenlabs-convai>` tag and
the footer text) to point the page at a different agent.

## Signed URL (private agents) — for later

Don't put your API key in frontend code. Instead, a minimal backend route:

```js
// server-side only
app.get("/signed-url", async (req, res) => {
  const r = await fetch(
    `https://api.elevenlabs.io/v1/convai/conversation/get-signed-url?agent_id=${process.env.AGENT_ID}`,
    { headers: { "xi-api-key": process.env.ELEVENLABS_API_KEY } }
  );
  const { signed_url } = await r.json();
  res.send(signed_url);
});
```

Then feed that URL to the widget/SDK instead of the plain agent ID.
