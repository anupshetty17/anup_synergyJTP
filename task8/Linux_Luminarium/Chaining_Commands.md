# pwn.college - Chaining commands (Linux Luminarium)

---

# Challenge 1: chaining with semicolons
> Run two commands one after another using ;

## Solve:
easy one, just stuck a ; between the two programs so the second one runs right after the first no matter what happens.
```
hacker@chaining~chaining-with-semicolons:~$ /challenge/pwn; /challenge/college
```

## Concepts Learnt
- ; just runs stuff one after the other, doesn't care if the first thing failed or not, it runs anyway

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 2: building on success
> Use && so the second command only runs if the first one succeeds.

## Solve:
ran both separately at first just to see what happens, and it basically told me off, said i need to chain them with && specifically. did that and it worked no drama.
```
hacker@chaining~building-on-success:~$ /challenge/first-success && /challenge/second
```

## Concepts Learnt
- && only runs the second command if the first one actually worked

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 3: handling failure
> Use || so the second command only runs if the first one fails.

## Solve:
this one was quick, just chained the failing program with || so the backup one kicks in since the first fails on purpose.
```
hacker@chaining~handling-failure:~$ /challenge/first-failure || /challenge/second
```

## Concepts Learnt
- || is basically the opposite of &&, only runs the second thing if the first one fails

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 4: your first shell script
> Write two commands into a file and run the file as a script.

## Solve:
tried just running x.sh straight up first, obviously didn't exist yet lol. so used echo to dump both commands into the file, one line then another with >>, then just ran the whole file with bash x.sh and boom.
```
hacker@chaining~your-first-shell-script:~$ echo /challenge/pwn > x.sh
hacker@chaining~your-first-shell-script:~$ echo /challenge/college >> x.sh
hacker@chaining~your-first-shell-script:~$ bash x.sh
```

## Concepts Learnt
- a shell script is honestly just a text file full of commands, bash reads it top to bottom
- > makes/overwrites a file, >> just tacks more onto the end without wiping it

## References
- pwn.college Linux Luminarium - Chaining commands module
- Google

---

# Challenge 5: redirecting script output
> Pipe a script's output into another program.

## Solve:
same script from before, just piped it into /challenge/solve this time instead of letting it print to screen.
```
hacker@chaining~redirecting-script-output:~$ bash x.sh | /challenge/solve
```

## Concepts Learnt
- you can pipe a whole script's output somewhere else same as any normal command basically

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 6: executable shell scripts
> Make a script runnable directly instead of always typing bash in front of it.

## Solve:
tried running it directly first, got permission denied since it wasn't executable yet. then i did something dumb, tried chmod on /challenge/solve instead of my own file, obviously got told operation not permitted cause that's not even mine to touch. realised the mistake, chmod'd my actual x.sh instead and then it ran fine on its own.
```
hacker@chaining~executable-shell-scripts:~$ chmod u+x x.sh
hacker@chaining~executable-shell-scripts:~$ /home/hacker/x.sh
```

## Concepts Learnt
- chmod u+x makes a file runnable directly, no need for bash infront every time
- gotta chmod the RIGHT file lol, learned that one the hard way

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 7: understanding shebangs
> Add a #!/bin/bash line at the top of a script.

## Solve:
typed #!/bin/bash straight into the terminal at first which obviously does nothing there, a shebang only matters when it's literally the first line inside a script file. also tried chmod on a file before i'd even made it, no such file error again. used printf this time to write the shebang and the actual command into the file in one go, chmod'd it, ran it.
```
hacker@chaining~understanding-shebangs:~$ printf '#!/bin/bash\necho "hack the planet"\n' > /home/hacker/solve.sh
hacker@chaining~understanding-shebangs:~$ chmod u+x /home/hacker/solve.sh
```

## Concepts Learnt
- the shebang only does anything as the first line of an actual script file, typing it in the terminal is pointless
- printf is actually pretty handy for writing multi line scripts in one shot using \n

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 8: reading shell scripts
> Read a script's source to figure out what input it wants.

## Solve:
cat'd /challenge/run first and saw it wanted an exact phrase typed in, "hack the PLANET", caps and everything. tried literally typing hack the PLANET like it was a command first which was obviously wrong, bash tried running "hack" as a program lol. ran /challenge/run properly this time and typed the phrase when it actually asked for input, got the flag.
```
hacker@chaining~reading-shell-scripts:~$ cat /challenge/run
hacker@chaining~reading-shell-scripts:~$ /challenge/run
hack the PLANET
```

## Concepts Learnt
- reading the source with cat first tells you exactly what it wants, way faster than just guessing around
- some stuff needs to be typed AS input to a running program, not run as its own separate command

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 9: scripting with arguments
> Write a script that uses $1 and $2 to grab its own arguments.

## Solve:
messed up the printf a few times in a row, kept forgetting to wrap the whole thing in quotes so it kept throwing usage errors at me. once i quoted the entire format string properly it finally wrote the script right, just a one liner that echoes the two args back swapped.
```
hacker@chaining~scripting-with-arguments:~$ printf '#!/bin/bash\necho "$2 $1"\n' > /home/hacker/solve.sh
hacker@chaining~scripting-with-arguments:~$ chmod u+x /home/hacker/solve.sh
```

## Concepts Learnt
- $1 and $2 are just the first and second args passed into the script
- printf really needs the whole format string in quotes or it just breaks apart weirdly

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 10: scripting with conditionals
> Use an if/then/fi block to check an argument.

## Solve:
got a bunch of syntax errors trying to write the if statement live in the terminal, mostly cause i kept forgetting the space after if (wrote if[ instead of if [, bash actually needs that space). tried spreading it across multiple lines too which just got messy fast. ended up just doing the whole thing with printf again in one go and that worked straight away.
```
hacker@chaining~scripting-with-conditionals:~$ printf '#!/bin/bash\nif [ "$1" == "pwn" ]; then\n    echo college\nfi\n' > /home/hacker/solve.sh
hacker@chaining~scripting-with-conditionals:~$ chmod u+x /home/hacker/solve.sh
```

## Concepts Learnt
- if [ ... ]; then needs spaces around the brackets, if[ with no space just isn't valid
- writing the whole block with printf in one shot is way less painful than typing it live and messing up halfway through

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 11: scripting with default cases
> Add an else branch for when the condition doesn't match.

## Solve:
made a few mistakes on this one ngl. put a random semicolon right before else which broke everything. then forgot to actually put echo infront of nope so bash tried running nope as an actual command instead of just printing it. also kept typing the path wrong, missing the leading slash (home/hacker/solve.sh instead of /home/hacker/solve.sh) so it kept saying no such file. fixed all three one at a time, finally worked for both cases.
```
hacker@chaining~scripting-with-default-cases:~$ printf '#!/bin/bash\nif [ "$1" == "pwn" ]; then\n    echo college\nelse\n    echo nope\nfi\n' > /home/hacker/solve.sh
hacker@chaining~scripting-with-default-cases:~$ chmod u+x /home/hacker/solve.sh
hacker@chaining~scripting-with-default-cases:~$ /challenge/run
```

## Concepts Learnt
- else doesn't need a semicolon before it, that just breaks it
- if you want a word printed you NEED echo infront of it or bash tries to run it as a command
- missing the leading slash in a path points to a totally different place, easy mistake to make when typing fast

## References
- pwn.college Linux Luminarium - Chaining commands module

---

# Challenge 12: scripting with multiple conditions
> Use elif to check more than two cases.

## Solve:
learned my lesson from the last two so this time just wrote the whole if/elif/elif/else thing straight with printf instead of testing it live first, and it actually worked first try for once.
```
hacker@chaining~scripting-with-multiple-conditions:~$ printf '#!/bin/bash\nif [ "$1" == "hack" ]; then\n    echo "the planet"\nelif [ "$1" == "pwn" ]; then\n    echo "college"\nelif [ "$1" == "learn" ]; then\n    echo "linux"\nelse\n    echo "unknown"\nfi\n' > /home/hacker/solve.sh
hacker@chaining~scripting-with-multiple-conditions:~$ chmod u+x /home/hacker/solve.sh
```

## Concepts Learnt
- elif lets you check more conditions after the first if without nesting a bunch of ifs inside each other
- writing the whole thing carefully with printf saved me from repeating the same dumb mistakes from before

## References
- pwn.college Linux Luminarium - Chaining commands module

---

## Module Summary
this module was basically about chaining commands and writing actual shell scripts. started off simple with ;, &&, and || for controlling when stuff runs, then got into writing real .sh files with echo and printf, chmod u+x to make them runnable, adding shebangs, if/else logic and elif chains near the end. made a bunch of small dumb mistakes along the way, missing spaces in if statements, forgetting echo before a word so bash tried running it, wrong paths missing a slash, printf strings not quoted right. got noticeably faster at not repeating the same mistakes by the last couple challenges though. basically came out of this actually getting how a shell script is just commands in a file and how bash handles conditions and arguments inside one.
