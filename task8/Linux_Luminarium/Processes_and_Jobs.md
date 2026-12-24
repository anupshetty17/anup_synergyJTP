# pwn.college - Processes and jobs (Linux Luminarium)


---

# Challenge 1: listing processes
> Use ps to see what processes are currently running.

## Solve:
Ran ps -ef first to see everything running, then also tried ps -aux just to compare the two formats. Tried running /hacker by mistake thinking it might be a program, but that obviously doesn't exist. Looking at the process list properly, I spotted the actual challenge binary was renamed to something like /challenge/7534-run-30433, so I ran that directly and got the flag.
```
hacker@processes~listing-processes:~$ ps -ef
hacker@processes~listing-processes:~$ ps -aux
hacker@processes~listing-processes:~$ /challenge/7534-run-30433
```

## Concepts Learnt
- ps -ef and ps -aux both list running processes, just in slightly different formats/columns.
- ps is useful for finding the real name of a program when it's been renamed, same idea as ls was for files.

## References
- pwn.college Linux Luminarium - Processes module

---

# Challenge 2: killing processes
> Find a running process and kill it using its PID.

## Solve:
Made a typo first, gerep instead of grep, so that obviously failed. Fixed it and grepped for the process but didn't see the process itself in the grep output that time. Ran ps -ef plain and found dont_run running with PID 110, so I killed it with kill 110. Then made another mistake typing pwn.college as if it were a command, which of course isn't one. Ran /challenge/dont_run directly and had to Ctrl-C out of it. When I grepped for dont_run again, the only match was the grep command itself matching its own search term, not the real process, so kill 154 failed since that process (the grep) had already finished by the time I tried to kill it. Tried a couple of made up filenames like /challenge/dsolve and /challenge/solve which don't exist. Used the trick ps -ef | grep '[d]ont_run' so grep wouldn't match its own command line this time, and by that point the real process was gone anyway. Ran /challenge/run and finally got the flag.
```
hacker@processes~killing-processes:~$ ps -ef
hacker@processes~killing-processes:~$ kill 110
hacker@processes~killing-processes:~$ /challenge/run
```

## Concepts Learnt
- kill PID sends a signal (by default, a termination request) to a running process by its process ID.
- If you grep for a process name in ps output, the grep command itself shows up in the results too since it also has that name in its command line. Wrapping one letter in brackets, like '[d]ont_run', is a trick to stop grep from matching its own search text.

## References
- pwn.college Linux Luminarium - Processes module

---

# Challenge 3: interrupting processes
> Use Ctrl-C to send an interrupt signal and stop a running process.

## Solve:
Accidentally sent a stray Ctrl-C into my first attempt without meaning to, and also fat-fingered the path once (/chaallenge/run). Once I ran /challenge/run properly, it told me straight up that it wouldn't give me the flag until I interrupted it with Ctrl-C, so I just did that.
```
hacker@processes~interrupting-processes:~$ /challenge/run
^C
```

## Concepts Learnt
- Ctrl-C sends an interrupt signal (SIGINT) to the currently running foreground process, which usually stops it.

## References
- pwn.college Linux Luminarium - Processes module

---

# Challenge 4: killing misbehaving processes
> Kill a process that's spamming a FIFO with fake data before the real flag gets lost in the noise.

## Solve:
Ran ps -ef to se the process id of /challenge/decoy and first i thought it is 113 and was trying to kill it but the terminal showed me  opernation not permitted then i ran /challenge/run which sends the flag to /tmp/flag_fifo and i opened another terminal to cat that file which gave me the flag
```
hacker@processes~killing-misbehaving-processes:~$ ps -ef
UID          PID    PPID  C STIME TTY          TIME CMD
root           1       0  0 15:27 ?        00:00:00 /sbin/docker-init -- /nix/var/nix/profiles/dojo-workspace/bin/dojo-init /run/dojo/bin/sleep 6
root           7       1  0 15:27 ?        00:00:00 /run/dojo/bin/sleep 6h
root         111       1  0 15:27 ?        00:00:00 sleep 6h
root         112       1  0 15:27 ?        00:00:00 sleep 6h
root         113       1  0 15:27 ?        00:00:00 su -c exec /challenge/decoy > /tmp/flag_fifo hacker
hacker       114     113  0 15:27 ?        00:00:00 /usr/bin/python3 /challenge/decoy
hacker       125       1  0 15:27 ?        00:00:00 /nix/store/nzhm2kbnlpp13kwvk192825y8pykhiag-ttyd-1.7.7/bin/ttyd --port 7681 --interface 0.0.0
hacker       129     125  0 15:27 pts/0    00:00:00 /run/dojo/bin/bash --login
hacker       147     125  0 15:28 pts/1    00:00:00 /run/dojo/bin/bash --login
hacker       153     147  0 15:29 pts/1    00:00:00 grep --color=auto /tmp/flag_fifo
hacker       154     129  0 15:30 pts/0    00:00:00 ps -ef
hacker@processes~killing-misbehaving-processes:~$ kill 1131
bash: kill: (1131) - No such process
hacker@processes~killing-misbehaving-processes:~$ kill 113
bash: kill: (113) - Operation not permitted
hacker@processes~killing-misbehaving-processes:~$ kill 114
hacker@processes~killing-misbehaving-processes:~$ /challenge/run
```

## Concepts Learnt
- A misbehaving background process can flood a shared resource like a FIFO with junk data, and you have to actually find and kill that process before you can read the real data cleanly.
- Reading a script with cat first, before running it, is a good way to understand exactly what it's going to do.

## References
- pwn.college Linux Luminarium - Processes module

---

# Challenge 5: suspending processes
> Suspend a process with Ctrl-Z and have a second copy running at the same time.

## Solve:
Typed just run by itself first out of habit, forgetting I needed the full path, so that obviously failed. Ran /challenge/run properly, it checked and said there wasn't a second copy of itself running yet. Suspended it with Ctrl-Z, then ran /challenge/run again, and this time it found the first (suspended) copy still sitting there as a process, counted that as "another version of me", and gave the flag.
```
hacker@processes~suspending-processes:~$ /challenge/run
^Z
hacker@processes~suspending-processes:~$ /challenge/run
```

## Concepts Learnt
- Ctrl-Z suspends (pauses) the current foreground process instead of killing it, it's still there, just stopped.
- A suspended process still counts as "running" as far as the process list is concerned.

## References
- pwn.college Linux Luminarium - Processes module

---

# Challenge 6: resuming processes
> Use fg to bring a suspended process back to the foreground.

## Solve:
Ran /challenge/run, suspended it with Ctrl-Z like before, then used fg to bring it back to life in the foreground, which gave the flag right away.
```
hacker@processes~resuming-processes:~$ /challenge/run
^Z
hacker@processes~resuming-processes:~$ fg
```

## Concepts Learnt
- fg resumes the most recently suspended (or backgrounded) job and brings it back into the foreground.

## References
- pwn.college Linux Luminarium - Processes module

---

# Challenge 7: backgrounding processes
> Suspend a process, then resume it running in the background instead of the foreground.

## Solve:
This one specifically wanted a second copy running AND not suspended. Suspended the first one with Ctrl-Z, then used bg to let it keep running in the background instead of foreground. Fat-fingered the path once again (/chaleenge/run) which obviously failed. Ran /challenge/run properly a second time, and it detected the first copy running happily in the background, not suspended, and gave the flag. The output overlapped a bit weirdly with my prompt since the background process was still printing stuff, had to just hit Enter a few times to sort it out like the challenge warned it would.
```
hacker@processes~backgrounding-processes:~$ /challenge/run
^Z
hacker@processes~backgrounding-processes:~$ bg
hacker@processes~backgrounding-processes:~$ /challenge/run
```

## Concepts Learnt
- bg resumes a suspended job but keeps it running in the background, instead of bringing it back to the foreground like fg does.
- A backgrounded process can still print output to your terminal while you keep typing, which can look messy but is normal.

## References
- pwn.college Linux Luminarium - Processes module

---

# Challenge 8: foregrounding processes
> Suspend, background, then bring a process back to the foreground without re-suspending it in between.

## Solve:
Suspended /challenge/run with Ctrl-Z like usual, but then made the mistake of using fg straight away, which brought it right back to the foreground, but it wanted me to background it first with bg before foregrounding it. Ran it again to restart the flow, but when I tried bg this time it said "no such job", since there wasn't actually a suspended job at that exact point for it to resume. again i restarted from xero and reread the sentences carefully and i was reached to get the flag.
```
hacker@processes~foregrounding-processes:~$ /challenge/run
^Z
hacker@processes~foregrounding-processes:~$ fg
hacker@processes~foregrounding-processes:~$ /challenge/run
hacker@processes~foregrounding-processes:~$ bg
bash: bg: current: no such job
hacker@processes~foregrounding-processes:~$ /challenge/run
To pass this level, you need to suspend me, resume the suspended process in the 
background, and *then* foreground it without re-suspending it! You can 
background me with Ctrl-Z (and resume me in the background with 'bg') or, if 
you're not ready to do that for whatever reason, just hit Enter and I'll exit!
^Z
[1]+  Stopped                    /challenge/run
hacker@processes~foregrounding-processes:~$ bg
[1]+ /challenge/run &
hacker@processes~foregrounding-processes:~$ 


Yay, I'm now running the background! Because of that, this text will probably 
overlap weirdly with the shell prompt. Don't panic; just hit Enter a few times 
to scroll this text out. After that, resume me into the foreground with 'fg'; 
I'll wait.

hacker@processes~foregrounding-processes:~$ fg
```

## Concepts Learnt
- The exact order matters here: suspend with Ctrl-Z, THEN background it with bg, THEN bring it to the foreground with fg, without suspending it again in the middle.
- bg only works if there's actually a currently suspended job to resume, otherwise it just errors out with "no such job".

## References
- pwn.college Linux Luminarium - Processes module

---

# Challenge 9: starting backgrounded processes
> Start a process directly in the background using & at the end of the command.

## Solve:
Just added an & at the end of the command to launch it straight into the background from the start, no need to suspend anything first this time.
```
hacker@processes~starting-backgrounded-processes:~$ /challenge/run &
```

## Concepts Learnt
- Adding & at the end of a command starts it running in the background immediately, instead of having to suspend a foreground process afterward.

## References
- pwn.college Linux Luminarium - Processes module

---

# Challenge 10: process exit codes
> Check a program's exit code using $? and pass it to another program.

## Solve:
Messed up the syntax at first, accidentally put echo in front of the whole thing instead of just checking $? separately. Also had a typo, sumbit-code instead of submit-code, so that errored out with file not found. Ran /challenge/get-code $? properly which this time exited with an error code, checked echo $? afterward and saw it was 51. Fixed my earlier typo and ran /challenge/submit-code 51, which was correct.
```
hacker@processes~process-exit-codes:~$ /challenge/get-code $?
hacker@processes~process-exit-codes:~$ echo $?
hacker@processes~process-exit-codes:~$ /challenge/submit-code 51
```

## Concepts Learnt
- $? holds the exit code of the last command that ran, and you can check it with echo $? right after.
- A non-zero exit code usually means the previous command failed or exited with an error in some way.

## References
- pwn.college Linux Luminarium - Processes module

---

## Module Summary
This module was about how Linux handles running processes. Learned to list processes with ps -ef and ps -aux, find and kill a specific one with kill and its PID, and use Ctrl-C to interrupt a running process. Also went through suspending a process with Ctrl-Z, resuming it in the foreground with fg, resuming it in the background with bg, and starting something directly in the background with &, plus checking a program's exit code with $?. Made a bunch of typos along the way (gerep instead of grep, sumbit-code instead of submit-code, a couple of mistyped paths) and got a bit stuck on two of the trickier ones, the misbehaving-process one where the FIFO was flooded with fake flags, and the foregrounding one where I kept getting the suspend/background/foreground order wrong, both still need a proper redo. Also leaned on ChatGPT a couple of times to understand the difference between suspending, backgrounding, and foregrounding a job since I kept mixing those up at first. Overall got a much clearer picture of how jobs and signals work in the shell.
