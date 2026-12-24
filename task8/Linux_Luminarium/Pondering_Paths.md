# Module 2: Pondering Paths (Linux Luminarium)

---

# Challenge 1:The Root
> Run the /pwn program using its absolute path

## Solve:
When I opened the terminal it showed something like `hacker@dojo:~$`. This is just the prompt that saying it is ready take command.To get flag,I had to run /pwn command
the actual command i ran for the challenge:
```
hacker@paths~the-root:~$ /pwn
```
This gave me the flag.

## Concepts Learnt
- / is a root directory, the very top of the file system
- Any path starting with / is absolute
- /pwn is an example for absolute path

## References
- pwn.college Linux Luminarium — Pondering paths module

---

# Challenge 2: Program and Absolute Paths
> Run /challenge/run using its absolute path

## Solve:
I just typed the full path starting from/. That is called an absolute path.Since /challenge/run already starts with /.so is works correctly
```
hacker@paths~program-and-absolute-paths:~$ /challenge/run
```

## Concepts Learnt
- An absolute path starts from / and always points to the same place,no matter where you are.

## References
- pwn.college Linux Luminarium — Pondering Paths module

---

# Challenge 3: Position thy self
> Run /challenge/run from inside a certain directory.

## Solve:
I first tried cd /challenge/run, but that failed because run is a file, not a folder.I ran /challenge/run from home, but it said I was in the wrong place.It wanted me in /etc/apt/sources.list.d, so I used cd to go there, then ran the program.
```
hacker@paths~position-thy-self:~$ /challenge/run
Incorrect...
You are not currently in the /etc/apt/sources.list.d directory.
Please use the `cd` utility to change directory appropriately.
hacker@paths~position-thy-self:~$ cd /etc/apt/sources.list.d
hacker@paths~position-thy-self:/etc/apt/sources.list.d$ /challenge/run
```

## Concepts Learnt
- cd only works on folders, not files.
- Even with an absolute path, the program can still check which folder you are standing in.

## References
- pwn.college Pondering Paths module

# Challenge 4:Position elsewhere
> Move to different folders one by one and run /challenge/run each time.

## Solve:
 This one had several levels. After every correct run, it told me the next folder to go to.I just used cd each time to move: /etc/apt/sources.list.d, then /var/log, then /sys, then /tmp, then /sys/kernel.After the last folder, I got the flag.
```
hacker@paths~position-elsewhere:~$ /challenge/run
Starting level 1.
Incorrect...
You are not currently in the /etc/apt/sources.list.d directory.
Please use the `cd` utility to change directory appropriately.
hacker@paths~position-elsewhere:~$ cd /etc/apt/sources.list.d
hacker@paths~position-elsewhere:/etc/apt/sources.list.d$ /challenge/run
Starting level 1.
Correct!!!
/challenge/run is an absolute path, invoked from the right directory!
Moving on to level 2
Please use the `cd` utility to change directory to /var/log
hacker@paths~position-elsewhere:/etc/apt/sources.list.d$ cd /var/log
hacker@paths~position-elsewhere:/var/log$ /challenge/run
Correct!!!
/challenge/run is an absolute path, invoked from the right directory!
Moving on to level 3
Please use the `cd` utility to change directory to /sys
hacker@paths~position-elsewhere:/var/log$ cd /sys
hacker@paths~position-elsewhere:/sys$ /challenge/run
Correct!!!
/challenge/run is an absolute path, invoked from the right directory!
Moving on to level 4
Please use the `cd` utility to change directory to /tmp
hacker@paths~position-elsewhere:/sys$ cd /tmp
hacker@paths~position-elsewhere:/tmp$ /challenge/run
Correct!!!  /challenge/run is an absolute path, invoked from the right directory!
Moving on to level 5
Please use the `cd` utility to change directory to /sys/kernel
hacker@paths~position-elsewhere:/tmp$ cd /sys/kernel
hacker@paths~position-elsewhere:/sys/kernel$ /challenge/run
Correct!!!
/challenge/run is an absolute path, invoked from the right directory
```

## Concepts Learnt
- You can use cd many times in a row to move through folders step by step.
- The command to run the program stays the same, only your current folder changes.

## References
- pwn.college Pondering Paths module

---

# Challenge 5: Explicit relative paths from /
> Run the program using a relative path with ./ in front.

## Solve:

First i used the command cd / to have a relative path to execute.I moved to / first, then ran ./challenge/run../ means "start looking from where I am right now."
```
hacker@paths~explicit-relative-paths-from-:~$ cd /
hacker@paths~explicit-relative-paths-from-:/$ ./challenge/run
```

## Concepts Learnt
- A relative path is based on your current folder, not on /.
- ./ means "the folder I am in right now."

## References
- pwn.college Pondering Paths module

---

# Challenge 6:Implicit relative path
> Run the program using a relative path, without typing ./ first.

## Solve:
I moved into /challenge using cd command, then ran ./run since the file was right there.
```
hacker@paths~implicit-relative-path:~$ cd /challenge
hacker@paths~implicit-relative-path:/challenge$ ./run
```

## Concepts Learnt
- Even if a program is in the same folder as you, you still need ./ in front of it to run it.
- Without ./, bash only looks in the folders listed in $PATH, not your current folder.

## References
- pwn.college Pondering Paths module

---

# Challenge 7:Home sweet home
> Figure out how ~ works and give the right argument to /challenge/run.

## Solve:
Running /challenge/run alone said it needed an argument.I tried cd LOOK:~ just to see what happens. It failed, that path doesn't exist.I used echo to test how ~ works. echo LOOK:~ printed it as plain text. But echo LOOK: ~ (with a space before ~) turned into /home/hacker. So ~ only turns into the home folder when it stands alone. I tried /home/hacker as the argument, but it was too long (over 3 characters).I tried /ho and just /, but both were outside my home folder. Finally I used ~/~ as the argument. This becomes /home/hacker/~, which is short after ~ expands and is inside my home folder. This worked.
```
hacker@paths~home-sweet-home:~$ /challenge/run
You must provide an argument to /challenge/run when you invoke it!
hacker@paths~home-sweet-home:~$ cd LOOK:~
bash: cd: LOOK:~: No such file or directory
hacker@paths~home-sweet-home:~$ echo LOOK:~
LOOK:~
hacker@paths~home-sweet-home:~$ echo LOOK: ~
LOOK: /home/hacker
hacker@paths~home-sweet-home:~$ /challenge/run /home/hacker
The argument you provided must not have been longer than 3 characters (it's 
currently 12 characters long)!
hacker@paths~home-sweet-home:~$ /challenge/run /ho
The argument you provided is not under your home directory!
hacker@paths~home-sweet-home:~$ /challenge/run /
The argument you provided is not under your home directory!
hacker@paths~home-sweet-home:~$ /challenge/run ~/~
```

## Concepts Learnt
- ~ is a shortcut for your home folder, but bash only expands it when it stands alone.
- The length check happens after ~ is already turned into the full path.
- ~ can be used inside a longer path too, like ~/~.

## References
- pwn.college Pondering Paths module

---

# Challenge 8:Implicit relativep paths from /
> Run the program using a relative path from / without ./.

## Solve:
I moved to /, then just typed challenge/run, no ./ needed. It still worked because the path already has a / in it, so bash knows to treat it as a path, not a plain command name.
```
hacker@paths~implicit-relative-paths-from-:~$ cd /
hacker@paths~implicit-relative-paths-from-:/$ challenge/run
```

## Concepts Learnt
- If a path has any / in it, bash treats it as a real path and does not search $PATH for it.
- You only need ./ when the path has no / in it at all, like just "run".

## References
- pwn.college Pondering Paths module

## Module Summary
I learned how Linux paths work, including absolute and relative paths. I understood how to navigate directories using "cd", use "~" for the home directory, and run programs from different locations. This module improved my understanding of Linux filesystem navigation.