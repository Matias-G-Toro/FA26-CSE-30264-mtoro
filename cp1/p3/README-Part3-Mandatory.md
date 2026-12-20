## Public IP addresses used:
+ TESTING SERVER (never in code, but start here): student10.cse.nd.edu - 129.74.152.140
+ EXTERNAL SERVER (`set6.txt`): student11.cse.nd.edu - 129.74.152.141

## How `set6.txt` was created.
+ We include the binary files and comments (and make sure everything is unique), rename the localhost address to the public IPv4 address of `student11` and we shuffle:
```bash
cat set3.txt set2b.txt | sort | uniq | shuf | sed 's/127.0.0.1/129.74.152.141/g'  > set6.txt
```
+ NOTE: We did not include anything faulty username/password/filename from `set4.txt`. We have already shown that in `cp1-part`, `cgrab` handles these errors properly. 

## Testing `--maxfiles N` and two clients over `student10`,`student11` using `set6.txt`

+fjkdasf TERMINAL 3 (client): Run `./change-set --scanset set6.txt`. The server now shows that it has a list of seven valid files to select from.
+ TERMINAL 3: Run `./full-client 127.0.0.1 54000 RandomID AuthTestOnly39#` and wait or 10-20 seconds for this command to repeat itself (feature from `cp1-part2`). Each time this re-triggers, the server will download 2 random files from `set6.txt` that we originally initialized

## Showing that this works with multiple clients
+  TERMINAL 1: `student11` grab server - run `python3 server-grab.py --port 54000 files.json` in `FA26-CSE-30264-mtoro/cp1/p3/p1_files`
+ TERMINAL 2: `student10` dispatch server - Run `./dispatch-server --maxfiles 2`
+ TERMINAL 3: `student10` client changeset - Run `./change-set --scanset set6.txt`
+ TERMINAL 3: `student10` client full-client - Run `./full-client 127.0.0.1 54000 RandomID AuthTestOnly39#`
+ TERMINAL 4: `student11` client full-client - Run  `./full-client 129.74.152.140 54000 RandomID AuthTestOnly39#`


