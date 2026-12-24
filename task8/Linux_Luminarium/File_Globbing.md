# pwn.college - File Globbing (Linux Luminarium)


---

# Challenge 1: matching with a wildcard (*)
> Use * to match part of a directory name and cd into it.

## Solve:
This one keeps kicking me back to /home/hacker if I don't cd the right way. I tried cd /* first but that just gave "too many arguments" since it matched everything in /. Then I tried cd /cha* thinking that would be enough, but it said the path was more than 4 characters and wasn't allowed. So I shortened it further to cd /ch* and that finally worked and dropped me into /challenge.
```
hacker@globbing~matching-with-:~$ cd /*
bash: cd: too many arguments
hacker@globbing~matching-with-:~$ cd /cha*
You specified the path to 'cd' to in more than 4 characters. Disallowed!
hacker@globbing~matching-with-:~$ cd /ch*
hacker@globbing~matching-with-:/challenge$ /challenge/run
```

## Concepts Learnt
- * matches any number of characters, so we can find the complete sentence
- the shell fills in the * before the command actually runs, cd never even sees the star itself.

## References
- pwn.college Linux Luminarium - File Globbing module

---

# Challenge 2: matching with question marks (?)
> Use ? to match exactly one character.

## Solve:
Same reset thing again. I tried cd /?hal?enge first but got told I used a disallowed character (c, l or the star). So this time I swapped every unknown letter for a ? one at a time and wrote cd /?ha??enge instead, and that got me in.
```
hacker@globbing~matching-with-:~$ cd /?hal?enge
You used either the 'c', 'l', or '*' characters. Disallowed!
hacker@globbing~matching-with-:~$ cd /?ha??enge
hacker@globbing~matching-with-:/challenge$ /challenge/run
```

## Concepts Learnt
- ? only stands for ONE character, not many like *.
- you can mix real letters and ? marks together as long as the total number of characters lines up right.

## References
- pwn.college Linux Luminarium - File Globbing module

---

# Challenge 3: matching with  ([ ])
> Use square brackets to match one out of a set of letters.

## Solve:
Went into /challenge/files and messed around with a few bracket patterns like file_[a] and file_[b] straight on /challenge/files, but that kept failing because /challenge/files is actually a directory not the program, so it just says "Is a directory" every time. Took me a second to realise I should be passing the glob to /challenge/run instead, not to /challenge/files. Once I did file_[bash] as the argument to run, it worked since i was confused i used chatgpt to give me a hint
```
hacker@globbing~matching-with-:~$ cd /challenge/files
hacker@globbing~matching-with-:/challenge/files$ /challenge/files file_[a]
bash: /challenge/files: Is a directory
hacker@globbing~matching-with-:/challenge/files$ /challenge/run file_[bash]
```

## Concepts Learnt
- [bash] means match any ONE character that is b, a, s, or h.
- /challenge/files was a folder here, not something I could run directly.

## References
- pwn.college Linux Luminarium - File Globbing module
- Chatgpt for hint

---

# Challenge 4: matching paths with []
> Use the same kind of glob but inside a full path this time.

## Solve:
Didn't even need to cd this time honestly, just gave the whole path directly to /challenge/run with the bracket glob stuck on the end of it.
```
hacker@globbing~matching-paths-with-:~$ /challenge/run /challenge/files/file_[bash]
```

## Concepts Learnt
- glob patterns like [bash] work fine in the middle of a full path too, not just as a whole filename by itself.

## References
- pwn.college Linux Luminarium - File Globbing module

---

# Challenge 5: multiple globs
> Match a file using more than one glob character in the same argument.

## Solve:
This one took a few tries. p** matched some file called pwning but that wasn't what the challenge actually wanted, it told me so directly. /p** got rejected for being too long. /p* accidentally matched /proc instead lol, definitely not what I meant. Then I tried putting quotes around it, '*p*', but quoting it stops it from expanding at all so that also failed. Dropped the quotes and just ran *p* plain, and that one finally worked.
```
hacker@globbing~multiple-globs:~$ cd /challenge/files
hacker@globbing~multiple-globs:/challenge/files$ /challenge/run *p*
```

## Concepts Learnt
- you can put more than one * in the same pattern, like *p*, to match names that just have "p" somewhere in the middle.
- quoting a glob pattern stops the shell from expanding it into a real filename, it just gets sent as literal text, which isn't what I wanted here.

## References
- pwn.college Linux Luminarium - File Globbing module

---

# Challenge 6: mixing globs
> Combine more than one type of glob (like character classes and *) in a single pattern.

## Solve:
I listed the files in /challenge/files first to see what was there. Most names were plain words. I then used a character class combined with a star, [cep]*, meaning "start with c, e, or p, followed by anything", which matched the right file.
```
hacker@globbing~mixing-globs:/challenge/files$ ls
hacker@globbing~mixing-globs:/challenge/files$ /challenge/run [cep]*
```

## Concepts Learnt
- Different glob types like [ ] and * can be combined in the same pattern to build more precise matches.
- Listing the folder with ls first makes it a lot easier to figure out which glob pattern will actually match the file you want.

## References
- pwn.college Linux Luminarium -  File Globbing module

---

# Challenge 7: exclusionary globbing
> Use [!...] to match anything that does NOT have those characters.

## Solve:
Tried file_[!pwn] first but the argument ended up too long. Then tried just [!pwn] on its own but it literally didn't match anything real, it just printed back the pattern itself since nothing fit. Added a * on the end, [!pwn]*, and that matched properly.
```
hacker@globbing~exclusionary-globbing:~$ cd /challenge/files
hacker@globbing~exclusionary-globbing:/challenge/files$ /challenge/run [!pwn]*
```

## Concepts Learnt
- [!...] is basically the opposite of a normal character class, matches ONE character that is NOT in the list.
- like most globs, it usually needs a * after it to actually catch the rest of a longer filename.

## References
- pwn.college Linux Luminarium - File Globbing module

---

# Challenge 8: tab completion
> Use the Tab key to auto complete a filename instead of typing it all out.

## Solve:
I got a bit stuck on this one because you can't really "type" a Tab press as text in a log, so a couple of my early attempts errored out weirdly since the terminal treated it as a broken command. I asked ChatGPT to explain how tab completion actually works since I hadn't really used it properly before this. Once it clicked that Tab just fills in the rest of a filename for you automatically, I realised the real file was just sitting in my current folder called pwncollege, and cat on that gave me the flag straight away.
```
hacker@globbing~tab-completion:~$ cd /challenge
hacker@globbing~tab-completion:/challenge$ cat /pwncollege
cat: /pwncollege: No such file or directory
hacker@globbing~tab-completion:/challenge$ cat pwncollege
```

## Concepts Learnt
- Tab completion is a real terminal feature, you can't fake it by typing the word "tab" or anything like that in a script.
- the file was in my current directory, so my first guess of an absolute path from / was wrong from the start.

## References
- pwn.college Linux Luminarium - File Globbing module
- ChatGPT, to actually understand how tab completion works since I was confused

---

# Challenge 9: multiple options for tab completion
> Sometimes tab completion has more than one match, so it lists all of them instead of picking one.

## Solve:
Tried completing "pwn" and it threw back a whole list of files that all start the same way, so I just had to go down the list one at a time with cat and check which one actually had a flag in it. Most of them just said "No flag in this file!" until I hit pwncollege-flag.
```
hacker@globbing~multiple-options-for-tab-completion:~$ cd /challenge/files
hacker@globbing~multiple-options-for-tab-completion:/challenge/files$ cat /challenge/files/pwn
No flag in this file!
hacker@globbing~multiple-options-for-tab-completion:/challenge/files$ cat /challenge/files/pwn-college
No flag in this file!
hacker@globbing~multiple-options-for-tab-completion:/challenge/files$ cat /challenge/files/pwn-the-planet
No flag in this file!
hacker@globbing~multiple-options-for-tab-completion:/challenge/files$ cat /challenge/files/pwncollege-flag
```

## Concepts Learnt
- when a bunch of files share the same start, tab completion (or just listing them out) shows every single match, so you gotta actually check each one.

## References
- pwn.college Linux Luminarium -  File Globbing module

---

# Challenge 10: tab completion on commands
> Tab completion isn't just for files, it works on command names too.

## Solve:
Plain cat pwncollege didn't find anything at all since the actual program had a longer weird name attached. The point was that Tab would've auto-filled the rest of it for me. I figured out the full command name and just ran it directly instead.
```
hacker@globbing~tab-completion-on-commands:~$ cat pwncollege
cat: pwncollege: No such file or directory
hacker@globbing~tab-completion-on-commands:~$ pwncollege-27105
```

## Concepts Learnt
- tab completion also works for the names of commands/programs sitting in your folder, not just regular filenames.

## References
- pwn.college Linux Luminarium - File Globbing module

---


## Module Summary
This module was all about globbing in the shell. Learned how * matches any number of characters, ? matches just one, and [ ] / [!...] matches or excludes specific characters. Also went through how tab completion works for both filenames and commands, and what to do when there's more than one match (just check each file one by one basically). Messed up a bunch of times along the way with quoting and picking the wrong glob, and had to ask ChatGPT once when the tab completion challenge confused me since you obviously can't type an actual Tab keypress into a log. Overall got a much better feel for how the shell expands these patterns before the command even runs.
