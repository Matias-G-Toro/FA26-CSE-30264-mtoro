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
