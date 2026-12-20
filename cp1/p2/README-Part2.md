Assume that the dispatch and auth servers are initiated with the following commands from `FA26-CSE-30264-toro/cp2/p2/`

+ The 100MiB download works. I am not including it in my Git commit becaues I got it graded for points last assignment.

**data server** (port 54043):

```bash
python3 ../p1/cp1/p1/stock/server-grab.py --port 5403 files.json
```

**auth server**

```bash
python3 
```


NOTE: Key assumption is that if the client sends a bad message or the server receives a rogue
connection that wants to put a bad password, it prints some logging error info and quits

KEY Assumption about `S->C CLRTOSCAN` messages:
+ We take from the socket programming guide: `https://docs.python.org/3/howto/sockets.html#socket-howto` 
+ "messages must either be fixed length (yuck), or be delimited (shrug), or indicate how long they are (much better), or end by shutting down the connection. The choice is entirely yours, (but some ways are righter than others)."
+ We assume that the CLRTOSCAN messages are *bounded length* such that we don't need to write any `full-client` loops to receive the server's CLRTOSCAN messages.

KEY ASSUMPTION ABOUT DISPATCH SERVER:
+ Grab server runs on port `54000` by default (as well, yep. TCP instead of UDP so it's fine; there's a whole different header, so the servers filter each others' packets out)
+ None yet; may run on a different port
+ In the example code, the "CLRTOSCAN" functionality was implemented

`scansets` and `clrtoscan`. I used `clrtscan` as an *iniializiation* directory. Converted the `json` format to plaintext format, and 

FULL-CLIENT:
+ It calls the C client. Logging is very loud: it all goes to standard output for grading purposes

CHANGESET:
+ Brings in text and json files from *both* clrtoscan and scansets, respectively

DISPATCH-SERVER UNLIMITED WAITING:
+ NOTE: this requirement is *not* filled (lsoing whichever assigned points may come with it)
+ The rubric has this requiremnt for the dispatch server: Wait for UDP messages on that specific port. It should wait for a while (one or two seconds) but not forever.
