Demonstration:

STEP 0 (file setup):
+ Clone into the directory:
```bash
git clone git@github.com:Matias-G-Toro/FA26-CSE-30264-mtoro.git
cd FA26-CSE-30264-mtoro
```
+ Make every relevant file executable:
```bash
make
chmod +x change-set dispatch-server full-client
```

STEP 1 (clients/servers setup):
+ Clone the project; open 4 terminals in the root directory of the project on the ND student machines.
+ The terminal assignments are:
+ TERMINAL 1 - dispatch-server
+ TERMINAL 2 - grab-server
+ TERMINAL 3 - full-client & change-set
+ TERMINAL 4 - viewing TESTING.md and running through its steps (should already be created)

STEP 2 (server process initialization):
+ Run `./dispatch-server -h` on TERMINAL 1 to see all of your options
+ Run `./dispatch-server` on TERMINAL 1.
+ Run `cd p1_files && python3 server-grab.py --port 54000 files.json` on TERMINAL 2.

STEP 3 (full-client):
+ Run all of these from TERMINAL 3
+ ./full-client -h` to see all of your options
+ `./full-client` - wrong number of args
+ `./full-client 127.0.0.1 54000 RandomID AuthTestOnly39#` - bypass security (wait 10-20 seconds if you wan to see it retry. All other commands do the same)
+ `./full-client 127.0.0.1 54000 GoIrishBeatStanford AuthTest` - log in normally
+ `./full-client 127.0.0.1 54000 GoIrishBeatStanford AuthTes` - fail to log in (wrong password)
+ `./full-client 127.0.0.1 54000 GoIrishBeatStanfor AuthTest` - fail to log in (wrong username)

STEP 4 (change-set):
+ Run all of these from TERMINAL 3:
+ `./change-set -h` to see all of your options
+ `./change-set` default initialization. This operation is idempotent. If you run everything from STEP 3, and it will function the same
+ `./change-set --host 127.0.0.1 --port 54000 --scanset clrtoscan/set1b.txt` o change to a different set. Run all commands from step 3 and observe the output
+ `./change-set --host 127.0.0.1 --port 54000 --scanset clrtoscan/set1b.tx` provides helpful error messages, for example
+ `./change-set --host 127.0.0.1 --port 54000 --scanset scansets/set1b.txt` to change to a different set.
