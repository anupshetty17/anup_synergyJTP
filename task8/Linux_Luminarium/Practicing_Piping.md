# pwn.college - Practicing Piping (Linux Luminarium)

---

# Challenge 1: redirecting output
> Redirect the output of a command into a file using >.

## Solve:
Straightforward one, just used echo with > to send "PWN" into a file called COLLEGE instead of printing it to the screen.
```
hacker@piping~redirecting-output:~$ echo PWN > COLLEGE
```

## Concepts Learnt
- > sends a command's output into a file instead of printing it on screen. If the file already exists it gets overwritten.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 2: redirecting more output
> Redirect the output of /challenge/run into a file called myflag.

## Solve:
Messed this one up a bit at first. Tried rm myflag but it didn't even exist yet. Then I made the mistake of echoing the text "/challenge/run" into myflag instead of actually running the program with redirection, so cat myflag just showed the text /challenge/run, not real output. Ran /challenge/run plain (no redirect) and it correctly told me I hadn't redirected anything yet. Once I understood the mistake, I just ran /challenge/run > myflag properly and it passed.
```
hacker@piping~redirecting-more-output:~$ rm myflag
rm: cannot remove 'myflag': No such file or directory
hacker@piping~redirecting-more-output:~$ /challenge/run > myflag
```

## Concepts Learnt
- Redirecting with > means actually running the program with > attached, not just writing its name into a file with echo. Those are two completely different things and I mixed them up at first.

## References
- pwn.college Linux Luminarium -Practicing Piping module

---

# Challenge 3: appending output
> Use >> to append output to a file instead of overwriting it.

## Solve:
This one confused me for a bit. First I tried /challenge/run >> ... but I didn't even see the full response since it got cut off. Then I tried /challenge/run > file which overwrote it and only kept the second half of a two-part flag, not the whole thing. I also tried some completely wrong stuff like typing stdout as if it were a command (bash: stdout: command not found) and cat stdout (also not a real file), which obviously didn't work since stdout isn't something you can just cat directly like that. After rereading the hint about the program writing the flag in two separate writes, I realized I needed >> so the second write appends after the first instead of wiping it out. Ran /challenge/run >> /home/hacker/the-flag and got both halves of the flag together this time.
```
hacker@piping~appending-output:~$ /challenge/run >> /home/hacker/the-flag
```

## Concepts Learnt
- > overwrites a file every time you redirect into it, so if a program writes multiple times, only the last write survives.
- >> instead adds new output onto the end of the file without erasing what was already there.
- stdout is not a real file you can cat, it's just the output stream itself.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 4: redirecting errors
> Redirect stdout and stderr to two different files using 1> and 2>.

## Solve:
Tried /challenge/run 2> myflag first which sent errors to myflag but nothing showed up since there was no actual error yet. Then tried 3> instructions which was the wrong file descriptor number entirely, so stdout still wasn't redirected and it failed. cat on both files just showed empty or fail messages for a while. Eventually got it with /challenge/run 1>myflag 2>instructions, redirecting stdout and stderr separately in the same command, and that passed.
```
hacker@piping~redirecting-errors:~$ /challenge/run 1>myflag 2>instructions
hacker@piping~redirecting-errors:~$ cat myflag
```

## Concepts Learnt
- 1> redirects standard output (stdout), 2> redirects standard error (stderr), and you can do both at once in one command.
- File descriptor numbers matter, using the wrong number like 3 instead of 1 means you're redirecting a completely different stream than you meant to.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 5: redirecting input
> Use < to feed a file into a program's input.

## Solve:
Typo'd the filename at first (echo PWN> COLLEGE), and also made a typo running /challernge/run instead of /challenge/run, so it obviously said no such file. Fixed both mistakes: wrote COLLEGE into a file called PWN, then ran /challenge/run < PWN to feed that file in as input.
```
hacker@piping~redirecting-input:~$ echo COLLEGE> PWN
hacker@piping~redirecting-input:~$ /challenge/run < PWN
```

## Concepts Learnt
- < feeds the contents of a file into a program's standard input, the opposite direction of >.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 6: grepping stored results
> Save output to a file, then grep through it to find the flag.

## Solve:
Ran /challenge/run > /tmp/data.txt to save the output first, which passed. Then messed up the grep syntax a couple times, typed a comma instead of a period in the filename by accident (data,txt), and also had the arguments backwards once (grep /tmp/data.txt flag instead of grep flag /tmp/data.txt). Then tried grep flag /tmp/data.txt which technically worked but printed a huge list of unrelated words that just happen to contain "flag" (like flagpole, flagship, camouflage, etc), way too much noise. Finally searched for the actual pattern grep pwn.college /tmp/data.txt and that pulled out just the real flag line.
```
hacker@piping~grepping-stored-results:~$ /challenge/run > /tmp/data.txt
hacker@piping~grepping-stored-results:~$ grep pwn.college /tmp/data.txt
```

## Concepts Learnt
- grep's argument order matters: it's grep PATTERN FILE, not the other way around.
- searching a vague word like "flag" can match a ton of unrelated words, searching for something more specific like pwn.college narrows it down properly.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 7: grepping live output
> Pipe a program's output directly into grep instead of saving it to a file first.

## Solve:
No need to save anything to a file this time, just piped /challenge/run straight into grep with |.
```
hacker@piping~grepping-live-output:~$ /challenge/run | grep pwn.college
```

## Concepts Learnt
- | connects one command's output directly into another command's input, without needing a file in between at all.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 8: grepping errors
> Pipe stderr specifically into grep, not just normal output.

## Solve:
Used 2>&1 to merge stderr into stdout first, then piped that combined stream into grep.
```
hacker@piping~grepping-errors:~$ /challenge/run 2>&1 | grep pwn.college
```

## Concepts Learnt
- 2>&1 redirects stderr into wherever stdout is currently going, so both streams end up combined and can be piped together into the same command.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 9: filtering with grep -v
> Use grep -v to filter OUT lines instead of matching them.

## Solve:
Piped the output through grep -v DECOY, which removes any lines containing the word DECOY and leaves everything else, including the real flag.
```
hacker@piping~filtering-with-grep-v:~$ /challenge/run | grep -v DECOY
```

## Concepts Learnt
- grep -v does the opposite of normal grep, it prints every line that does NOT match the pattern.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 10: filtering with sed
> Use sed to remove unwanted text from a stream.

## Solve:
Running /challenge/run alone printed the flag but with the word FAKEFLAG jammed between literally every character, completely unreadable. Tried running sed by itself first which obviously did nothing useful since it had no input piped into it. Fixed it by piping /challenge/run straight into sed s/FAKEFLAG//g, which strips out every occurrence of FAKEFLAG and left the actual clean flag.
```
hacker@piping~filtering-with-sed:~$ /challenge/run | sed s/FAKEFLAG//g
```

## Concepts Learnt
- sed s/PATTERN//g finds every occurrence of PATTERN in the input and deletes it.
- sed needs something piped into it to actually do anything, running it alone with nothing feeding in just sits there.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 11: process substitution for input
> Use <(...) to treat a command's output like a file for diff.

## Solve:
Used diff with two <(...) process substitutions, one for the normal output and one for the version with the flag mixed in, and diff showed the one extra line that was the actual flag.
```
hacker@piping~process-substitution-for-input:~$ diff <(/challenge/print_decoys) <(/challenge/print_decoys_and_flag)
```

## Concepts Learnt
- <(command) runs a command and makes its output act like a temporary file, so tools like diff that expect files can compare live command output directly.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 12: writing to multiple programs
> Use tee with process substitution to send output to two programs at once.

## Solve:
Got tripped up a couple times here. First tried tee /challenge/the /challenge/planet directly, but tee treated those as literal files to write to, not programs to run, and got permission denied on both since they're actual executables, not writable files. Then wrote broken syntax with a stray space (tee>(challenge/the) > (/challenge/planet)) which just gave a syntax error. Fixed it by using proper process substitution for both without any extra spaces: tee >(/challenge/the) >(/challenge/planet).
```
hacker@piping~writing-to-multiple-programs:~$ /challenge/hack | tee >(/challenge/the) >(/challenge/planet)
```

## Concepts Learnt
- tee copies its input to multiple destinations at once, and combined with >(...) those destinations can be running programs instead of plain files.
- syntax matters a lot here, an extra space or missing > in the wrong spot breaks the whole command.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 13: split piping stderr and stdout
> Send stdout and stderr to two different programs using > >(...) and 2> >(...).

## Solve:
First attempt was wrong, I put >(/challenge/planet) and 2>(/challenge/the) directly as if they were arguments, but the error message actually explained clearly that just writing >(something) without a > in front of it passes it as an argument, not a redirection. Needed an actual > (or 2>) right before the process substitution for it to count as a real redirect. Fixed it with /challenge/hack > >(/challenge/planet) 2> >(/challenge/the), redirecting stdout and stderr to two separate running programs.
```
hacker@piping~split-piping-stderr-and-stdout:~$ /challenge/hack > >(/challenge/planet) 2> >(/challenge/the)
```

## Concepts Learnt
- cmd >(something) alone is just passing a filename-like argument, it does NOT redirect anything on its own.
- cmd > >(something) is what actually redirects stdout into that process, same idea with 2> >(something) for stderr.

## References
- pwn.college Linux Luminarium - Practicing  Piping module

---

# Challenge 14: named pipes
> Create a FIFO with mkfifo and use it like a special file that connects a writer and a reader.

## Solve:
First created the actual named pipe with mkfifo /tmp/flag_fifo, since it didn't exist yet. Then ran /challenge/run > /tmp/flag_fifo, and it just sat there, since a FIFO blocks until something is reading from the other end at the same time. Once I opened another read on it with cat /tmp/flag_fifo, both sides connected and the flag came through.
```
hacker@piping~named-pipes:~$ mkfifo /tmp/flag_fifo
hacker@piping~named-pipes:~$ /challenge/run > /tmp/flag_fifo
hacker@piping~named-pipes:~$ cat /tmp/flag_fifo
```

## Concepts Learnt
- mkfifo creates a named pipe, a special file that connects a writer and a reader together instead of storing data like a normal file.
- Both the write side and the read side of a FIFO need to be open at the same time, or the write just blocks and waits.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

# Challenge 15: duplicating piped data with tee
> Use tee to inspect data flowing through a pipeline instead of just guessing.

## Solve:
First tried the plain pipeline /challenge/pwn | tee /tmp/pwn-output | /challenge/college but it failed since I hadn't given pwn the right secret yet. Used cat /tmp/pwn-output (the copy tee saved) to actually see what secret code was expected. Tried passing just the code by itself (/challenge/pwn c7oDFbJ6) but that still failed since it needed the proper --secret flag in front of it. Fixed it with /challenge/pwn --secret c7oDFbJ6 | /challenge/college and that finally passed the secret through correctly.
```
hacker@piping~duplicating-piped-data-with-tee:~$ /challenge/pwn | tee /tmp/pwn-output | /challenge/college
hacker@piping~duplicating-piped-data-with-tee:~$ cat /tmp/pwn-output
hacker@piping~duplicating-piped-data-with-tee:~$ /challenge/pwn --secret c7oDFbJ6 | /challenge/college
```

## Concepts Learnt
- tee lets you save a copy of data as it passes through a pipeline, so you can inspect what's actually flowing through without breaking the pipeline itself.
- reading the exact usage/hint text carefully (like needing --secret before the value) saves a lot of guessing.

## References
- pwn.college Linux Luminarium - Practicing Piping module

---

## Module Summary
This module was about redirecting input and output in the shell. Went through >, >>, <, 1>, 2>, and 2>&1 for controlling stdout, stderr, and input, then moved into piping with |, filtering with grep, grep -v, and sed, and finished with more advanced stuff like process substitution (<(...) and > >(...)), tee for duplicating a stream to multiple places, and named pipes with mkfifo. Got quite a few errors along the way, mixed up echoing text vs actually redirecting a program's real output, overwrote a flag by using > instead of >>, messed up file descriptor numbers, had syntax errors with process substitution more than once, and made a bunch of small typos in filenames. Also used ChatGPT a couple of times to get unstuck when the redirection errors weren't making sense to me, especially on the process substitution and split piping ones. Overall came out with a much clearer picture of how stdin, stdout, stderr, and pipes actually connect programs together.