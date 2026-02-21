# Program Design

## Overview

This program implements a TCP client-server application in Python. The client accepts an integer from the user, connects to the server, and exchanges name and number messages. The server receives the client message, validates the number, picks its own number, computes the sum, and sends its reply back. Both sides print informative status messages throughout.

## Architecture

The system consists of two independent Python scripts:

- **server.py** — Binds to a TCP port, listens for connections in a loop, parses incoming messages, validates input, computes a sum, and replies.
- **client.py** — Prompts for user input, connects to the server, sends a formatted message, receives the reply, displays all values, and closes.

## Message Protocol

Both sides communicate using a simple pipe-delimited text protocol over TCP:

```
<name>|<integer>
```

For example: `"Client of Ayub|57"` or `"Server of Ayub|42"`. The message is UTF-8 encoded, sent via `sendall()`, and received in a single 1024-byte buffer. This is sufficient for short name strings and small integers.

## How It Works — Step by Step

1. The server starts, binds to `0.0.0.0:5000`, and begins listening.
2. The client prompts the user for an integer between 1 and 100.
3. The client opens a TCP connection to the server and sends `"<CLIENT_NAME>|<number>"`.
4. The server receives the message, splits on `"|"`, and extracts the client name and number.
5. The server checks if the number is in the valid range (1–100). If not, it shuts down.
6. The server prints both names, client number, server number (42), and their sum.
7. The server sends back `"<SERVER_NAME>|42"` to the client.
8. The client receives the reply, parses it, prints all four values, and terminates.

## Design Tradeoffs

**Single-threaded server:** The server handles one client at a time. This is simple and sufficient for this assignment, but would not scale to multiple simultaneous clients. A threaded or async design would be needed in production.

**Fixed server number:** The server always uses 42. This makes outputs deterministic and easy to verify, as required.

**Plain-text pipe protocol:** Using `"name|number"` is easy to implement and debug. A binary protocol would be more efficient but harder to inspect.

**No input validation on client:** The client does not verify the user enters a number in range before sending. Adding this check client-side would prevent unnecessary network round-trips.

## Possible Improvements

- Add input validation on the client side before connecting.
- Make the server multi-threaded to handle concurrent clients.
- Allow the server number to be randomized each connection.
- Add a retry/reconnect mechanism on the client.
- Use JSON instead of pipe-delimited text for a more standard protocol format.