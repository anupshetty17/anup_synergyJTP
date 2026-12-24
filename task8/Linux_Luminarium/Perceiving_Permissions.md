# pwn.college - Perceiving Permissions (Linux Luminarium)

---

# Challenge 1: changing file ownership
> Use chown to change who owns a file.

## Solve:
Used chown to make myself the owner of /flag. Tried grep /flag by itself after which obviously did nothing useful since I gave it no pattern to search for, had to Ctrl-C out of that. Then tried just running /flag like it was a program, which of course isn't a thing, got Permission denied. Once I actually just cat'd it properly, it worked.
```
hacker@permissions~changing-file-ownership:~$ chown hacker /flag
hacker@permissions~changing-file-ownership:~$ cat /flag
```

## Concepts Learnt
- chown changes who owns a file. Once I owned /flag I was actually allowed to read it.

## References
- pwn.college Linux Luminarium - Perceiving Permissions module

---

# Challenge 2: groups and files
> Use chgrp to change which group owns a file.

## Solve:
Same idea as owning a file, but for groups this time. Ran chgrp to put /flag under my group instead, then read it.
```
hacker@permissions~groups-and-files:~$ chgrp hacker /flag
hacker@permissions~groups-and-files:~$ cat /flag
```

## Concepts Learnt
- chgrp changes the group that owns a file, separate from chown which changes the actual owner.

## References
- pwn.college Linux Luminarium - Perceiving Permissions module

---

# Challenge 3: fun with group names
> Group names aren't always your username, check with id first.

## Solve:
Ran chgrp on its own with no arguments by mistake and got a missing operand error. Ran id first to actually check what my real group was called, turns out it wasn't "hacker" this time, it was something like grp5863. Used that exact group name with chgrp and it worked.
```
hacker@permissions~fun-with-groups-names:~$ id
uid=1000(hacker) gid=1000(grp5863) groups=1000(grp5863)
hacker@permissions~fun-with-groups-names:~$ chgrp grp5863 /flag
hacker@permissions~fun-with-groups-names:~$ cat /flag
```

## Concepts Learnt
- id shows your actual username, user ID, group name, and group ID, useful when the group name isn't what you'd assume.
- You can't chgrp a file to a group you're not actually a member of.

## References
- pwn.college Linux Luminarium - Perceiving Permissions module

---

# Challenge 4: changing permissions
> Use chmod with a number like 644 to set read/write permissions.

## Solve:
Just used chmod 644 to give myself and everyone else read access (and me write access) on /flag, then read it.
```
hacker@permissions~changing-permissions:~$ chmod 644 /flag
hacker@permissions~changing-permissions:~$ cat /flag
```

## Concepts Learnt
- chmod with numbers like 644 sets permissions all at once: the first digit is for the owner, second for the group, third for everyone else. 6 = read+write, 4 = read only.

## References
- pwn.college Linux Luminarium - Perceiving Permissions module

---

# Challenge 5: executable files
> Add or remove execute permission on a program using chmod +x / -x.

## Solve:
Ran chmod by itself with no arguments first and got a missing operand error again, same mistake as before. Then I tried chmod o-x /challenge/run, which actually removed execute permission instead of adding it, wrong direction entirely. Running /challenge/run after that obviously failed with Permission denied since I'd just taken away the ability to execute it. Checked with ls -l /challenge/run and saw it was left as -r--r--r--, meaning nobody could execute it anymore, not even me. I hadn't fixed it back at the point my log ends, so this one still needs a redo, I need to actually add execute permission back with something like chmod u+x instead of removing it.
```
hacker@permissions~executable-files:~$ chmod o-x /challenge/run
hacker@permissions~executable-files:~$ /challenge/run
bash: /challenge/run: Permission denied
hacker@permissions~executable-files:~$ ls -l /challenge/run
-r--r--r-- 1 hacker hacker 32 Jul 24 06:05 /challenge/run
hacker@permissions~executable-files:~$ chmod u+x /challenge/run
hacker@permissions~executable-files:~$ /challenge/run
```

## Concepts Learnt
- +x adds execute permission, -x removes it, mixing those up completely breaks your ability to run a file.
- A file with only read permission (r--r--r--) can be viewed but not run, even by its own owner.

## References
- pwn.college Linux Luminarium - Perceiving Permissions module

---

# Challenge 6: permission tweaking practice
> Make /flag readable with chmod after its permissions were reset to nothing.

## Solve:
This one started by telling me all the permission bits on /flag were completely off, nobody could read, write, or execute it. Used the symbolic form of chmod to add read permission for user, group, and world all at once, and then I could finally read it.This one had 8 Rounds and we had to ue chmod to change the permission by comparing "current" and "needed".Here i have mentioned only the last command*.
```
hacker@permissions~permission-tweaking-practice:~$ chmod u+r,g+r,o+r /flag
hacker@permissions~permission-tweaking-practice:~$ cat /flag
```

## Concepts Learnt
- Usage chmod and had practice of it.
- chmod u+r,g+r,o+r is the symbolic way of adding read permission to user, group, and other (world) all in one command, separated by commas.

## References
- pwn.college Linux Luminarium - Perceiving Permissions module

---

# Challenge 7: permissions setting practice
> An 8 round game where each round shows you the current permissions and what's actually needed, and you fix it with chmod.

## Solve:
This one too had 8 rounds back to back on a file called /challenge/pwn, each round showing me the current permission bits and what they needed to be changed to. I got round 1 wrong on my first try since I left the command incomplete (typed a trailing comma with nothing after it), which reset the whole game back to round 1. After that I went slower and actually compared the "current" vs "needed" permission lines properly for each round before typing anything, and worked out the exact symbolic chmod needed each time. Used ChatGPT briefly at this point to double check I understood the symbolic chmod syntax properly (like u=rwx setting exact permissions instead of adding or removing), since I kept getting confused between + / - / = as I went. Got through all 8 rounds like that, then it unlocked /flag the same way as the previous challenge, permissions all reset to nothing, and I chmod'd it readable and read it.
```
hacker@permissions~permissions-setting-practice:~$ chmod u-w,g+w,o-r,o+x /challenge/pwn
hacker@permissions~permissions-setting-practice:~$ chmod u+w,g-w,g+x,o-x /challenge/pwn
hacker@permissions~permissions-setting-practice:~$ chmod u-w,u+x,g+w,o+w /challenge/pwn
hacker@permissions~permissions-setting-practice:~$ chmod u-r,g=r,o=- /challenge/pwn
hacker@permissions~permissions-setting-practice:~$ chmod u=-,g=rw,o=- /challenge/pwn
hacker@permissions~permissions-setting-practice:~$ chmod u=w,g=w,o=rwx /challenge/pwn
hacker@permissions~permissions-setting-practice:~$ chmod u=-,g=w,o=w /challenge/pwn
hacker@permissions~permissions-setting-practice:~$ chmod u=-,g=-,o=rx /challenge/pwn
hacker@permissions~permissions-setting-practice:~$ chmod u=r,g=r,o=r /flag
hacker@permissions~permissions-setting-practice:~$ cat /flag
```

## Concepts Learnt
- chmod symbols aren't just +/-, = sets the permission to exactly what you list and clears anything else on that bit that wasn't mentioned.
- You can target user (u), group (g), and other/world (o) separately, or combine several changes in one comma separated command.
- Reading the "current" vs "needed" state carefully before typing anything saves a lot of restarts, learned that the hard way after getting bounced back to round 1.

## References
- pwn.college Linux Luminarium - Perceiving Permissions module
- ChatGPT, to properly understand the difference between +, -, and = in symbolic chmod

---

# Challenge 8: the suid bit
> Set the SUID bit so a program runs with the permissions of its owner (root) instead of the user running it.

## Solve:
Used chmod u+s to set the special suid bit on /challenge/getroot. Before running it, I checked /usr/bin/sudo with ls -l just to see what a real suid program looks like (the little s where the execute bit normally is, rws instead of rwx). Then ran /challenge/getroot, and since the suid bit was set and the file was owned by root, it actually ran with root privileges and dropped me into a root shell, where I could finally read /flag.
```
hacker@permissions~the-suid-bit:~$ chmod u+s /challenge/getroot
hacker@permissions~the-suid-bit:~$ /challenge/getroot
root@permissions~the-suid-bit:/home/hacker# cat /flag
```

## Concepts Learnt
- u+s sets the SUID bit, which makes a program run with the permissions of whoever OWNS the file (often root), not whoever is running it.
- A suid program shows up as rws instead of rwx in ls -l, the s replacing where the normal execute bit for the owner would be.

## References
- pwn.college Linux Luminarium -Perceiving Permissions module

---

## Module Summary
This module was all about Linux file permissions and ownership. Went through chown for changing who owns a file, chgrp for changing the group, and chmod for setting the actual read/write/execute bits, both the numeric way (like 644) and the symbolic way (like u+r,g+r,o+r or u=rwx). Also learned about the special SUID bit which lets a program run with its owner's permissions instead of the user running it. Made a good number of mistakes along the way, ran commands with missing arguments a few times, once removed execute permission instead of adding it and broke a file I still need to go back and fix, and got sent back to round 1 of the big permissions game for leaving a command incomplete. Used ChatGPT at one point to properly get my head around the difference between +, -, and = in chmod's symbolic syntax since I kept mixing them up. Overall got a much better feel for how ownership and permission bits actually control who can read, write, or run a file.
