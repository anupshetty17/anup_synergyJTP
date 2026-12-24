# pwn.college - Pondering PATH (Linux Luminarium)

---

# Challenge 1: the PATH variable
> Empty out PATH and see what happens when a program tries to run other commands.

## Solve:
Set PATH to literally nothing, then ran /challenge/run. The program tried to rm /flag internally, but since PATH was empty, bash had nowhere to go looking for the rm binary, so it just said "No such file or directory" like rm doesn't even exist. Since it couldn't find rm to delete the flag, the flag survived and it just handed it to me.
```
hacker@path~the-path-variable:~$ PATH=""
hacker@path~the-path-variable:~$ /challenge/run
Trying to remove /flag...
```

## Concepts Learnt
- PATH is just a list of folders bash checks when you type a bare command name like rm instead of a full path like /usr/bin/rm.
- Empty PATH means literally no folders to search, so even basic commands stop resolving, and the program calling them breaks.

## References
- pwn.college Linux Luminarium - PATH module

---

# Challenge 2: setting PATH
> Point PATH at a specific folder so a program can find the command it needs.

## Solve:
This one flipped it around, instead of breaking things by emptying PATH, I had to set PATH properly to a folder it gave me (/challenge/more_commands/) so that when /challenge/run went looking for 'win', it could actually find it and launch it.
```
hacker@path~setting-path:~$ PATH=/challenge/more_commands/
hacker@path~setting-path:~$ /challenge/run
Invoking 'win'....
Congratulations! You properly set the flag and 'win' has launched!
```

## Concepts Learnt
- Setting PATH to a folder tells bash (and anything else that resolves commands) to look there for binaries by name.
- If the command you need isn't in any folder listed in PATH, it won't be found, no matter how "real" the file is.

## References
- pwn.college Linux Luminarium - PATH module

---

# Challenge 3: finding commands
> Use which to figure out exactly which file gets run for a given command name.

## Solve:
Used which on 'win' to see exactly which file on disk actually gets executed when you type that command. It pointed me to some specific path buried under /challenge/paths/14424/win, so I just cat'd the flag sitting right next to it.
```
hacker@path~finding-commands:~$ which win
/challenge/paths/14424/win
hacker@path~finding-commands:~$ cat /challenge/paths/14424/flag
```

## Concepts Learnt
- which tells you the actual full path of the binary that would run for a given command name, based on your current PATH.
- Handy for confirming exactly which copy of a command you're about to run when there could be several floating around.

## References
- pwn.college Linux Luminarium - PATH module

---

# Challenge 4: adding commands
> Write your own script, make it executable, and put its folder in PATH so the challenge picks it up as a real command.

## Solve:
Wrote my own little 'win' script by hand into /tmp/win that just cats /flag, made it executable with chmod, then pointed PATH at /tmp. When /challenge/run went looking for 'win', it found my fake one instead of anything official, and ran it, since as far as bash is concerned, it's just a command living in a folder that's on PATH.
```
hacker@path~adding-commands:~$ printf '#!/bin/bash\n/usr/bin/cat /flag\n' > /tmp/win
hacker@path~adding-commands:~$ chmod u+x /tmp/win
hacker@path~adding-commands:~$ PATH=/tmp
hacker@path~adding-commands:~$ /challenge/run
Invoking 'win'....
```

## Concepts Learnt
- A "command" is really just any executable file sitting in a folder that's on PATH, nothing magic about it, I can make my own.
- printf into a file plus chmod +x is enough to turn a couple lines of bash into a working command that other programs can invoke by name.

## References
- pwn.college Linux Luminarium - PATH module

---

# Challenge 5: hijacking commands
> Same idea as adding a command, except this time you're overriding an existing command name (rm) that the target program already relies on.

## Solve:
This one took a couple of messy tries. First attempt I made /tmp/rm just exit 0 (basically do nothing), figuring that'd stop it from actually deleting the flag, set PATH to /tmp, and ran /challenge/run. It printed "Trying to remove /flag..." and then just sat there, no flag came out, since doing nothing isn't the same as proving I read the flag. Got a bit of terminal chaos after that, Ctrl-C'd a few times, accidentally typed 'win' out of habit from the earlier challenges which obviously wasn't a thing here, and even had a paste glitch where some escape codes leaked into the prompt and bash choked on it. Cleaned that up, then actually rewrote /tmp/rm properly, this time to just cat /flag instead of doing nothing, re-chmod'd it, reset PATH to /tmp again, and ran /challenge/run one more time. It called 'rm' like normal, except my hijacked version ran instead of the real one, and it printed the flag straight out.
```
hacker@path~hijacking-commands:~$ printf '#!/bin/bash\nexit 0\n' > /tmp/rm
hacker@path~hijacking-commands:~$ /usr/bin/chmod u+x /tmp/rm
hacker@path~hijacking-commands:~$ PATH=/tmp
hacker@path~hijacking-commands:~$ /challenge/run
Trying to remove /flag...
hacker@path~hijacking-commands:~$ printf '#!/bin/bash\n/usr/bin/cat /flag\n' > /tmp/rm
hacker@path~hijacking-commands:~$ /usr/bin/chmod u+x /tmp/rm
hacker@path~hijacking-commands:~$ PATH=/tmp
hacker@path~hijacking-commands:~$ /challenge/run
Trying to remove /flag...
```

## Concepts Learnt
- You can hijack an existing, well-known command name (like rm) the exact same way you'd add a brand new one, just put your own file named "rm" somewhere earlier in PATH.
- Just blocking the real action (exit 0 doing nothing) isn't enough if the challenge wants proof you can actually read the flag, my fake command needs to do something useful, not just survive.


## References
- pwn.college Linux Luminarium - PATH module

---

## Module Summary
This module was all about the PATH environment variable and how bash actually finds commands. Started by emptying PATH completely and watching a program's internal rm call fail outright since there was nowhere left to search. Then flipped it around and set PATH properly to make a program's internal command resolve and run. Used which to see exactly which file on disk backs a given command name. From there it escalated into writing my own scripts and dropping them into a folder that's on PATH, first adding a brand new command ('win') that didn't otherwise exist, then hijacking an existing one (rm) so my version quietly ran instead of the real one. Had a messy final challenge, first try didn't actually prove anything since it just made rm a no-op, and some Ctrl-C/paste weirdness in the terminal along the way, but got there by rewriting the hijacked rm to actually cat the flag itself. Basically walked away with a much clearer picture of "a command is just a file in a folder that's on PATH," which is the whole trick behind all five of these.
