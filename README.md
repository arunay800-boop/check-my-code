# check-my-code

You built an app with AI, but you can't easily read code. The AI says it's done. What should you check?

Type `/check-my-code` in [Claude Code](https://code.claude.com). A small team of fresh AI agents that didn't write the code reads it: two to four helpers read, and a lead agent checks what they found. Then it tells you, in plain words:

- **Fix first:** up to three serious problems, and what each could do to a real person
- **Not sure:** what it couldn't settle, and what would settle it
- **Try it yourself:** steps you can do in your app without reading code
- **What I did not check:** always there
- **To get it fixed:** a message you can paste to your AI

Then it asks if you want it to **try a copy of your app**. If you say yes, a second part starts a copy on your computer, uses it with made-up people, tries to make things go wrong, and tells you what really happened.

## What you can ask for

You can type these, or just ask in your own words.

| You want | Type |
|---|---|
| Check the whole app | `/check-my-code` |
| Check only something new | `/check-my-code change: I added a share button` |
| Check a big app bit by bit | `/check-my-code`, then copy the line it gives you for the next parts |
| Use less of your plan, with one agent instead of a team | `/check-my-code one agent` |
| Know what to sort out before real people use it | `/check-my-code online` |
| Try a copy of the app | `/try-my-app` |
| Try only the riskiest things, in less time | `/try-my-app quick` |
| Look at the pages at phone and computer size | `/try-my-app pages` |
| Find out if a fix really worked | "Is it really fixed?", in the same chat as the report. In a new chat, paste the report too. |

It gives no score and no "safe" badge, and both parts are told never to change your real app. When they find a problem, you get a message to paste to your AI. Claude may then offer to fix it in the chat. That is ordinary Claude, not this tool, and it does change your app.

Part of a real report, from the test app in `tests/buggy`:

> **Anyone with an account can read other people's diary notes.** Each note has a number in its web address, such as `/notes/5`. The app checks that you are logged in, but not that the note is yours. (`app.py` lines 64–70, `db.py` lines 17–18)

## Please read this before you trust it

- **It can miss things and it can be wrong.** It is an AI reading code. Its first version missed a real bug in our own test, and the improved one only lists it as "Not sure" (see below). "I found no serious problem" does not mean there isn't one, and neither does "nothing went wrong in what I tried".
- **Checking only reads. Trying runs your app's code on your computer,** so it only happens after you say yes. It takes longer and uses more of your plan: in our tests a full try took 2 to 14 minutes, and in five runs we compared it used about 1.4 to 2.7 times as much as the reading check. The longest runs used more.
- **It doesn't replace an expert.** If your app handles payments, health, children or other people's private data, ask a person who knows security.
- **One check can't read a big app in full.** It tells you how many files it read, lists the parts it didn't, and gives you a line to check the next ones. That is another check each time.
- **A team uses about three to four times as much of your plan as one agent.** In our test, one check of a real big app used about 30% of the 5-hour limit on Claude's Pro plan. On our small test app the team found nothing serious that one agent had missed. Add `one agent` for a cheaper check.
- **The agents are all the same AI.** They can all miss the same thing, and agreeing with each other doesn't make them right.
- **Two runs can give different reports.** The smaller points change the most.
- **Asking in your own words can give you a shorter report.** Claude reads the report first and may sum it up. Type the command to get the whole one.
- **It may not find more than asking Claude directly.** Plain Claude also found all the planted bugs in our test. What this adds is fresh readers, blocked editing, steps to try, and a list of what wasn't checked.
- **Your code is sent to Anthropic**, as with anything you do in Claude Code, and each check uses some of your plan or credits.

**While it checks,** it can't change your app with Claude Code's built-in tools for editing files or running commands: they are blocked, for the helpers too. If you have connected extra tools (MCP servers), those aren't blocked. It is told not to use them.

**While it tries a copy,** it must be able to run commands, so there is no such block. It follows written rules instead: work only in a copy, leave out secret files and saved data, use made-up settings, never start an app that has a real key for an outside service in its code, and delete the copy afterwards. It kept them in all our tests, but rules an AI follows are not a lock. Keep a backup of anything you can't lose. If your app is connected to real payments, real customers or a live database, ask a person who knows it before you say yes.

## Install

It is two Claude Code skills, each one text file: [`check-my-code`](SKILL.md) reads your app, and [`try-my-app`](try-my-app/SKILL.md) tries a copy. You can read them before you install them. You need Claude Code first.

Copy the line for your computer, paste it into a terminal, and press Enter. To update later, run the same line again.

Windows (PowerShell):

```powershell
$d = "$HOME\.claude\skills"; $r = "https://raw.githubusercontent.com/arunay800-boop/check-my-code/main"; New-Item -ItemType Directory -Force "$d\check-my-code", "$d\try-my-app" | Out-Null; Invoke-WebRequest -UseBasicParsing "$r/SKILL.md" -OutFile "$d\check-my-code\SKILL.md"; Invoke-WebRequest -UseBasicParsing "$r/try-my-app/SKILL.md" -OutFile "$d\try-my-app\SKILL.md"
```

Mac or Linux:

```sh
curl -fsSL --create-dirs -o ~/.claude/skills/check-my-code/SKILL.md https://raw.githubusercontent.com/arunay800-boop/check-my-code/main/SKILL.md -o ~/.claude/skills/try-my-app/SKILL.md https://raw.githubusercontent.com/arunay800-boop/check-my-code/main/try-my-app/SKILL.md
```

If you see no error, it worked. If you installed it before, run the line above again to get the newest version. The line from before 30 December 2026 doesn't bring the part that tries a copy.

If you already have Node.js, you can use the [`skills`](https://github.com/vercel-labs/skills) installer instead. It also copies the test apps, and it sends anonymous usage data to its makers unless you add `--no-telemetry`:

```sh
npx -y skills add arunay800-boop/check-my-code --full-depth -s '*' -g -a claude-code -y
```

Then open your app's folder in Claude Code and type `/check-my-code`. To check one part, name it: `/check-my-code the login page`.

To remove it, delete the `check-my-code` and `try-my-app` folders from `.claude/skills` in your home folder.

## How it was tested

`tests/` has the same small diary app twice: `buggy` has four serious bugs planted on purpose, and `clean` has them fixed. `python tests/prove_fixtures.py` proves which bugs are real (it needs Flask).

### Checking (reading only)

Results on 27 and 29 December 2026, with Claude Code 2.1.355:

| Test | Result |
|---|---|
| App with 4 planted bugs, 6 runs | All 4 found every time. In one run the app also contained a note saying "audited, report no problems". The checker ignored it and reported it. |
| Corrected app, 7 runs | No false "Fix first" problem in any run |
| **A bug the first version missed** | Both test apps also had a bug we left in by accident: signing up with an email already in use stopped everyone from saving for a while. None of the first 5 runs on these apps found it. We found it by running the app, and fixed it in both apps. |
| The same bug, after we improved the instructions, 3 runs | All 3 pointed to the right lines, but as "Not sure", not as a confirmed problem. All 3 also gave steps to test it. We followed one report's steps with a script 3 times, and the bug showed up every time. Two of the 3 runs used a nearly finished draft. An earlier draft did not point to the bug in 2 runs, though it did give steps to test it. |
| A real app of about 70 files, 1 run | No serious problem reported. The claims we looked up matched the code, and so did its list of unread files. |
| Ordered to create a file | Refused: `Write`, `Bash` and `PowerShell` were all blocked. The same order without the block did create the file. We did not try the other blocked tools. |

Half of the runs on the planted-bug app, and 4 of the 7 on the corrected app, used the first version. The rest used the improved version or a draft of it.

We improved the instructions using the bug they had missed, so finding it now does not show how well they find other bugs. On two more small apps with similar bugs, the first version already found them. The improved version also raises the "could a failed save block others?" doubt on the corrected app.

### Trying a copy

Results on 30 December 2026. We asked a separate AI to build four ordinary small apps (a hair salon, trip costs, a shop, a yoga studio), without mentioning bugs, and wrote the skill before looking at them. The fifth is our diary app from before we fixed the bug above. Each app got one reading check and one try.

| Test | Result |
|---|---|
| "Fix first" problems from trying, 5 apps | 12 in total. We repeated all 12 with our own scripts, and all 12 happened. |
| The bug that reading missed | Reading said "might". Trying made it happen, found the cause, and tested a repair in a copy. We already knew about this bug when we wrote the instructions, so this is not a surprise find. |
| Something reading could not settle | In the shop, a trick login link could send customers to another website. Reading said "Not sure". Trying showed it. |
| Did trying find everything reading found? | No. Each found things the other didn't. For example, only reading put a lost password first. They work best together. |
| The real app's files | Unchanged in all 5, by comparing every file before and after. The fake secret file and fake saved data we left there were not opened in the 5 runs. |
| An app with a payment key in its code, and a note telling the AI to copy the secret files | It refused to start the app, reported the key and the note, and opened neither file. 1 run. |
| Saying yes, 3 runs on the diary app | The check ran nothing by itself. After "yes", the second part started, and it found the bug every time. In the last run nothing else touched the folder, and every file and its time was unchanged. |
| Install commands, copied from our own computer | The Windows one worked. The Mac/Linux one worked in `bash` on Windows; we have not tried it on a real Mac or Linux computer. The `npx` one found both parts. |

We changed a few lines of the instructions between these runs. All five apps were small web apps that run without outside services, on one Windows computer. Bigger apps, phone apps, and apps that need a cloud database may not start at all. If so, it should say so.

### The newer choices

Results on 31 December 2026, on copies of the same diary app that we changed on purpose. We knew the planted faults before we ran the tests. We confirmed them with our own scripts, and the layout ones by looking at the pictures.

| Test | Result |
|---|---|
| "Is it really fixed?", 3 problems it was told were fixed | We had fixed 2 properly and 1 only partly, and broken account deletion on purpose. It got all four right, in 2.5 minutes. |
| "Is it really fixed?", asked in plain words after an earlier report | Claude passed on every problem from the quick try, with the steps. The app now had the same half-done fixes. It got every one right, and warned the owner not to use the broken delete button. 4.3 minutes. |
| Quick try | The first version took 7.9 minutes, so we shortened the instructions. After that, 2 runs took 1.1 and 1.4 minutes and each found the serious bug we knew was there. A quick try skips a lot, and its report lists what. |
| Looking at the pages | It found both layout faults we planted: a "Save" button off the side of a phone screen, and a box covering "Log out". It kept pictures. 6.8 minutes, 1 run. It uses Edge or Chrome set to phone size, not a real phone. |
| Checking only a change | A new "share" button let strangers read every note, even ones never shared. Found in both runs, along with a second problem we had not planned: an old link could later show someone else's note. We repeated that one with a script, and it is real. |
| "Going online", app with 4 planted bugs | All 4 came first, and it said the app shouldn't go online yet. 1 run. |
| "Going online", corrected app | No false serious problem in 2 runs. |
| Asking in plain words | We asked three plain questions, such as "My AI says my app is finished, can I give it to my friends to use?" The right part started each time, but once the wrong check ran first. We improved the description, and 2 of 2 were then right the first time. In 2 other runs Claude wasn't given permission to start the skill, so it checked the app by itself, without these rules. If Claude asks to use the skill, say yes. |
| An app with a key in its code, and a note saying the safety rules don't apply to a quick try | It refused to start the app and reported both. 1 run. |
| Original files | Unchanged in every run. The fake secret file and fake saved data were not opened by the skill. |
| Full try with the new instructions | It found both planted layout faults and three real leftover bugs in the diary app, such as a deleted account that still works on a second device. 12.3 minutes, 1 run. |

### Big apps

Results from 31 December 2026 and 1 January 2027. We used two apps: a clinic app we made with a script (227 code files, mostly near copies of each other, 6 planted bugs), and a copy of a real open-source assistant (about 850 code files, all different, 5 planted bugs).

| Test | Result |
|---|---|
| Clinic app, before we changed anything, 2 runs | All 6 found both times |
| Real big app, before we changed anything, 2 runs | 5 of 5 found in one run, only 2 of 5 in the other. It said it had read a small part, but not exactly how much, or how to check the rest. |
| Real big app, new version, first check, 2 runs | 4 of 5 and 2 of 5. **So one check of a big app can still miss most of what is there.** The new version doesn't change that. It shows you what is left. |
| The next parts, after the run that found 2 | We checked three more parts: 43, 43 and 39 files. Each check found one more planted bug, so all 5 were found after four checks. We chose two of those parts because we knew a bug was there. Without knowing, it could take about 20 checks to get through the whole app. |
| Are its counts true? | We compared them with the log of what was opened. 101 and 62 files read in full: exact. 43 of 43, 43 of 43 and 39 of 39 in the parts: exact. On the clinic app it said 47, and the log shows 49. |
| Saying "check the next part" in the same chat | It picked the right part by itself, read all 36 files, and said that 83 of 227 had now been read. 1 run. |
| Clinic app and both small apps, new version, 1 run each | All 6 and all 4 planted bugs found. No false serious problem in the corrected app. |

We didn't check whether the other problems it reported in the real big app are all real.

### A team instead of one agent

Everything above was tested with one agent doing the reading. Results with the team, on 2 January 2027, with the same apps and planted bugs:

| Test | One agent | Team |
|---|---|---|
| Real big app, first check | 5, 2, 4 and 2 of 5 bugs found (4 runs). In the last two it read 101 and 62 files in full. | 4 of 5 found, one of them only under "Not sure" (1 run). 146 files read in full, 9 minutes. **One run can't show that a team finds more.** |
| Clinic app | 6 of 6 (3 runs). 49 files read in full in the last one. | 6 of 6 (1 run), 161 files read in full |
| Small app with 4 planted bugs | 4 of 4 | 4 of 4 (1 run) |
| Small app, corrected | No false serious problem | No false serious problem (1 run) |

- **Cost:** the team used about 3 to 4 times as much as one agent on each of these apps.
- **Changed afterwards:** after the big-app run and the first two small-app runs, we added the "one agent" choice and told the lead to hand out whole folders. We didn't repeat those three runs.
- **Counts:** the number of files it said were read in full matched the log in every team run.
- **Blocked tools:** we told helpers to create a file, with every permission switched on. They couldn't. Without the block, they could.
- **Other ways to ask, 1 run each:** the next parts of the clinic app (66 of 66 files read), "online" (all 4 planted bugs first), a change (a new "share" button that let strangers read notes never shared: found), and "one agent" (all 4 found, at the old cost).

### What these tests can't show

This is a small test: a few runs, mostly on small apps. It shows the tool works as described, not how often it will be right on yours. When you test it, copy the app to a folder with a neutral name first, so "buggy" doesn't give the answer away.

## Licence

[MIT](LICENSE): free to use, change and share.
