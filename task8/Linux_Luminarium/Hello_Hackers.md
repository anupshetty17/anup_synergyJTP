# Module 1: Hello Hackers (Linux Luminarium)

---

# Challenge 1: Intro to Commands
> First challenge, just getting used to the terminal.

## Solve:
When I opened the terminal it showed something like `hacker@dojo:~$`. This is just the prompt — `hacker` is my username, and the `$` means I'm a normal user (not admin). If it was `#` instead, that would mean admin/root.

First I just typed `whoami` to see my username printed. Then I ran the actual command needed for the challenge:
```
hacker@dojo:~$ whoami
hacker
hacker@dojo:~$ hello
```
This gave me the flag.

## Concepts Learnt
- What the terminal prompt actually means
- How to run a simple command
- After a command finishes, the terminal goes back to the prompt so you can type the next one

## References
- pwn.college Linux Luminarium — Hello Hackers module

---

# Challenge 2: Intro to Arguments
> This one needed me to pass extra info to a command.

## Solve:
Here I learned the use of echo as command which just prints the argument (word return after that),Here I too learned that you can give a command "extra data" after its name — that's called an argument. So instead of just `hello`, I had to run:
```
hacker@dojo:~$echo Hello
hello
hacker@dojo:~$hello hackers
```
`hackers` here is the argument. Got the flag after this.

## Concepts Learnt
- Commands can take arguments (extra info after the command name)
- Linux is case-sensitive, so `hello` and `HELLO` are not the same thing

## References
- pwn.college Linux Luminarium — Hello Hackers module

---

# Challenge 3: Command History
> This one was about the terminal remembering old commands.

## Solve:
Turns out the terminal keeps a history of everything you type. So instead of typing a new command, I just pressed the Up arrow key on the keyboard, and it brought back a previous command that already had the flag in it.
```
hacker@dojo:~$[pressed the Up arrow key to see the previous command]
```

## Concepts Learnt
- The terminal saves a history of past commands
- You can scroll through old commands using the Up/Down arrow keys
- Handy so you don't have to retype long commands

## References
- pwn.college Linux Luminarium — Hello Hackers module

---

## Module Summary
This was the first module, so it was mostly about getting comfortable with the terminal — understanding the prompt, running basic commands, passing arguments, and using command history to see past commands.
