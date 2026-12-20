

## Public IP addresses used:
+ TESTING SERVER (never in code, but start here): student10.cse.nd.edu - 129.74.152.140
+ EXTERNAL SERVER (`set6.txt`): student11.cse.nd.edu - 129.74.152.141


## How `set6.txt` was created.
+ We include the binary files and comments (and make sure everything is unique), rename the localhost address to the public IPv4 address of `student11` and we shuffle:
```bash
cat set3.txt set2b.txt | sort | uniq | shuf | sed 's/127.0.0.1/129.74.152.141/g'  > set6.txt
```
+ NOTE: The Unknown file/Bad auth comments lose their meaning. They are handleded by `cp1-part1` by `cgrab`
