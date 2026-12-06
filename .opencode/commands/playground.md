---
description: Start the SlopLang playground on the given port (default 8080)
---

# Playground

Start the local SlopLang web playground from the project root.

Requested port: `$ARGUMENTS` (when empty, use `8080`).

Currently listening TCP sockets:

!`lsof -nP -iTCP -sTCP:LISTEN`

1. **Check for an existing Sloperator server.** Run:

   ```bash
   pgrep -af "[p]layground/server.py"
   ```

   If it prints a running `playground/server.py` process, report its PID and URL and stop instead
   of starting a second server.
2. **Check the port.** Use the requested port in a normal shell call, never inside the injected
   block:

   ```bash
   lsof -nP -iTCP:<port> -sTCP:LISTEN
   ```

   If anything is listening, report which process owns it and stop instead of starting a server on
   an occupied port.
3. **Start the server.** Run it in the background on the requested port:

   ```bash
   uv run playground/server.py <port>
   ```

4. **Report the URL.** Confirm the server is serving `http://localhost:<port>` and give that URL to
   the user. Leave it running; the user can stop it with Ctrl+C when done.
