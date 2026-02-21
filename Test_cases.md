# Test Cases

## Test 1 — Normal Input (in range)

**Input:** Client sends `57`.  
**Expected:** Server receives `57`, replies with `42`. Sum = `99`. Both sides print correct names, numbers, and sum.  
**Result:** ✅ PASS. Output verified manually.

## Test 2 — Boundary Values

**Input:** Client sends `1` (minimum). Expected: Accepted, sum = `43`.  
**Input:** Client sends `100` (maximum). Expected: Accepted, sum = `142`.  
**Result:** ✅ PASS.

## Test 3 — Out-of-Range Input (server shutdown)

**Input:** Client sends `0` or `101`.  
**Expected:** Server prints shutdown message, terminates loop, releases socket.  
**Result:** ✅ PASS. Server exits cleanly.

## Test 4 — Multiple Sequential Clients

Three clients connected one after the other. Expected: Each exchange completes correctly before the next begins.  
**Result:** ✅ PASS. Server loops correctly after each connection.

## Test 5 — Cross-Student Interoperability

Client tested against a classmate's server and vice versa. Both implementations use the same `name|number` protocol. Name strings, numbers, and sums printed correctly on both ends.  
**Result:** ✅ PASS.

## Known Limitations

- **No client-side range validation** — if the user enters `0` or a negative number, it will be sent to the server, which will then shut down. A fix would be to validate before connecting.
- **Single-threaded** — only one client can be served at a time.
- **No error handling** for malformed messages or dropped connections mid-transfer.

---

## Running Instructions

### Prerequisites

- Python 3.x installed (any modern version — no third-party libraries required).
- Both client and server must be able to reach each other over TCP on port `5000`.

### Starting the Server

Open a terminal and run:

```bash
python server.py
```

The server will print its name and begin listening on port `5000`. Keep this terminal open.

### Running the Client

Open a second terminal and run:

```bash
python client.py
```

When prompted, enter an integer between 1 and 100 and press Enter. The client will connect, exchange messages, display results, and exit.

### Connecting to a Remote Server

To connect to a classmate's server, edit the `SERVER_HOST` variable in `client.py` to their IP address:

```python
SERVER_HOST = "<their IP address>"
```

Then run the client as normal.

### Shutting Down the Server

Send any integer outside the range 1–100 from the client (e.g., enter `0` or `200`). The server will print a shutdown message and terminate cleanly.