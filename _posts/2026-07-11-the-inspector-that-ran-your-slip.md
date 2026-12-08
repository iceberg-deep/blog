---
layout: post
title: "The Inspector That Ran Your Slip"
subtitle: "HTB DevHub, where a debug console left facing the street runs whatever command you name, a blind box is made to hold its answer up to the glass, and every service hands you the exact secret that opens the next one"
date: 2026-07-11 12:00:00 +0000
description: "HTB DevHub walkthrough. A medium Linux box built as a ladder of MCP services, each running as the next user up and leaking the one secret you need: unauth inspector RCE, blind in-band exfil, ps-leaked token, root key dump."
image: /assets/og/devhub.png
tags: [hackthebox, writeup]
---

DevHub looks like a place that ships developer tooling, and that is exactly how it dies. The front page is a painted door with nothing behind it, and the real machine is a stack of MCP services wired nose to tail, each one running as the next user up the ladder and each one leaking the precise secret that opens the door above it. It starts with a debugging console left facing the internet with no password, a tool built to trust whoever holds it, now held by you. The box is blind and it will not phone home, so the whole middle of the game is making a silent machine hold its answers up to a window you were always allowed to look through. Nothing here is memory corruption. Every lock is somebody trusting a config field, a process list, or a hardcoded key to be exactly the harmless thing it claimed to be.

```
        d e v h u b            (medium · linux)
        =========================
        the front door is painted on.
        the real one has no lock at all.
                        |
                        v
        you name a command.   the inspector runs it.
        you ask what happened. the box says nothing.
                        |
                        v
        so you stop asking it to speak, and you make
        it hold the answer up to a window you can see.
                        |
                        v
        every service runs as the next user up, and
        leaks the one secret that opens the door above.
                                              . . .
```

DevHub has retired. The full chain, from the open inspector to root's key, follows below.

<!-- seal:body -->

## 0x01 · the one door and its inspector

DevHub answers on two ports up front and keeps the interesting one quiet.

```
PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 8.9p1 Ubuntu
80/tcp   open  http    nginx 1.18.0 (Ubuntu)
```

Port 80 bounces you to `devhub.htb`, an internal-development-platform brochure with a lot of chrome and nothing behind it. No routes, no vhosts, no login that bites back. It is a painted door. Spend twenty minutes there and you have spent twenty minutes.

The real surface is a port the polite scans skip. Sweep the full range and one more service is sitting there wide open.

```
6274/tcp open  MCPJam Inspector (node)   npx @mcpjam/inspector@1.4.2
```

Pin that. MCPJam Inspector is a developer console for MCP servers, the little pipes that let an AI model call tools. An inspector is a debugging toy, and debugging toys are built to trust whoever is holding them, because the person holding a debugger is supposed to already own the machine. This one is bound to every interface with no password. It is a workshop with the master control panel left facing the street.

## 0x02 · the field that ran whatever you named

The inspector has an endpoint whose whole job is to start a server for you to poke at. You hand it a config, it launches the thing, you inspect it.

```
POST /api/mcp/connect
{ "serverConfig": { "command": "...", "args": ["..."] }, "serverId": "..." }
```

Read that config again. A `command` and its `args`, spawned on the host, with nobody checking who asked. This is the oldest mistake in the book wearing a very modern outfit. The field is meant to name a trusted local program. It will just as happily name a shell (same class as CVE-2025-49596).

Think of a workshop foreman with a button that runs whatever is written on the next order slip. The slip is supposed to say assemble part A. You write run out to the safe and read me what is inside, and the foreman, who only knows how to obey slips, walks off to do it. He was never taught to ask whether the slip made sense. So you write a slip that runs your command, and it runs as the service user, `mcp-dev`.

```
serverConfig => { "command":"[ a shell ]", "args":["-c","[ your command ]"] }
```

And here the box starts earning its difficulty, because the reply tells you nothing. Whatever you spawn, the endpoint answers with the same flat `Connection closed`. Standard output is never handed back. The foreman does the work and shuts the door without a word.

## 0x03 · making a blind box read itself aloud

You have code execution and no way to hear the result. Worse, the two obvious escapes are both nailed shut.

First, the box will not phone home. A reverse shell asks the target to open a line back to you, and every one of those calls hangs until it times out, on every port. The egress is filtered. It can hear you knock but it cannot call out. Verify your own listener with a quick local hit so you do not blame your own catcher. It is fine. The box simply will not talk back the ordinary way.

So you stop asking the box to speak and you make it hold up a sign you were always going to be shown. An MCP server, when the inspector connects to it, introduces itself by listing its tools, and every tool comes with a description string. That description is data the inspector will read back to you by design. So instead of spawning a shell, you spawn a tiny real MCP server, a few lines of node, whose one job is to run your command and stuff the base64 of the output into a tool description. Then you ask the inspector for the tool list and read your answer off the label.

```
# 1. spawn a throwaway MCP server that runs your cmd and puts base64(output)
#    into its tool's description field:
POST /api/mcp/connect   { "serverConfig": { [ node one-liner: run cmd, return output as a tool description ] }, "serverId":"[ a fresh id ]" }

# 2. read the description straight back out:
POST /api/mcp/tools/list   { "serverId":"[ the same fresh id ]" }
=> tool.description = "[ base64 of your command output ]"
```

It is talking to someone through a soundproof window. You cannot hear a word, but you can slide a form under the glass that says fill in the blank, and when they hold the form back up to the glass, the blank is your answer. The menu of tools was always going to be shown to you. You just decided what it said.

One trap that will cost you an hour if you miss it. The inspector caches results per `serverId`. Reuse an id and you get the stale tool list from last time, and you will swear the command failed when it never ran. Mint a fresh id every call.

Now you can see. First thing you read is the ground under your feet.

```
id  =>  uid=1001(mcp-dev)
```

## 0x04 · the key you left in its pocket

Blind exfil through a tool description is a fine way to answer one question at a time. It is a miserable way to live. So you trade the peephole for a real door.

You already run commands as `mcp-dev`, and `mcp-dev` owns its own home directory, which means it owns the list of keys allowed to log in as it. SSH keeps that guest list in one file, and it trusts the file completely. Add your own public key to it and the front door now opens for you with no password (`22/tcp` was open the whole time).

```
[ via the exfil RCE, append your public key to /home/mcp-dev/.ssh/authorized_keys ]
ssh mcp-dev@<target>          # your key, no password
```

It is like slipping your own name onto the approved-visitors clipboard at the desk. Nobody forged anything. The guard checks the list, your name is on the list, the guard waves you through every time after. You are now a real user on the machine with a real shell, and the silence stops mattering.

## 0x05 · the token riding the process list

From a shell, you look at what else is alive. Something is running as another user, and it is carrying a secret out in the open.

```
ps aux  =>  analyst  jupyter-lab ... --ServerApp.token=[ the jupyter token ]  (127.0.0.1:8888)
```

Jupyter is a browser notebook that runs live code, and this one belongs to `analyst`. It is protected by a token, and the token is right there in the command line that started it. On Linux, every process publishes its own arguments through `/proc`, and anyone on the box can read them. Handing a password on the command line is like writing the safe combination on a sticky note and pressing it to the outside of the safe. The lock is strong. The note undoes it.

Jupyter binds to localhost only, so you tunnel it out over the SSH session you already hold, then use the token to open a kernel and run code inside it. A notebook kernel is just Python that executes as whoever launched it, so every line you run is a line run as `analyst`.

```
# forward the localhost-only jupyter over your ssh session, then:
#   POST /api/kernels        (auth with the leaked token)  -> new kernel
#   run code over the kernel websocket -> executes as analyst
```

That is `user.txt`, and it is the pivot you needed.

```
cat /home/analyst/user.txt
████████████████████████████████
```

While you are `analyst`, you read a file only `analyst` can, the source of the next service up. Inside it, in plain text, is that service's API key.

```
cat /opt/opsmcp/server.py   =>   API_KEY = "[ the opsmcp api key ]"
```

## 0x06 · the root that dumped its own key

That source you just read describes a small Flask service, opsmcp, bound to localhost on port 5000. Two facts about it matter, and together they are the whole endgame. It runs as root. And it authenticates callers with one static key that never changes, the key you just lifted from its own source.

A root process answering HTTP is a program that can touch any file on the disk, waiting to be told which one. The only thing standing between you and that power is a password, and you are holding it.

Reading the source further, the service advertises a tidy little list of safe tools. But the code defines one more that the list never mentions, `ops._admin_dump`, and it is callable if you name it directly. Ask it for `ssh_keys` and the root process reads root's own private SSH key off disk and hands it back to you.

```
# tunnel localhost:5000 out over ssh, then:
POST /tools/call
  X-API-Key: [ the opsmcp api key ]
  { "name":"ops._admin_dump", "arguments":{ "target":"ssh_keys", "confirm":true } }
=> [ root's private ssh key ]
```

It is a kiosk with a posted menu that swears it only sells coffee and tea. But the cook will make anything you can name, and one of the unlisted items is hand the customer the manager's house key. The menu was never the limit. It was just the part they printed. Hiding a dangerous function instead of removing it is not a lock. It is a curtain.

Root's key opens root's own front door.

```
ssh -i [ root's private key ] root@<target>
cat /root/root.txt
████████████████████████████████
```

## 0x07 · beyond root

Stand at the top and look back down the stairs, because the shape of this box is the lesson. Every service runs as the next identity up, and every service leaks exactly the one thing you need to reach it.

```
nginx    root       0.0.0.0:80     painted door, static only
mcpjam   mcp-dev    0.0.0.0:6274   no auth, spawns commands   -> foothold
jupyter  analyst    127.0.0.1:8888 token leaks in ps args     -> analyst
opsmcp   root       127.0.0.1:5000 static key + hidden dump   -> root
```

It is a ladder built out of trust between neighbors. The inspector trusts whoever reaches it. The process list trusts that nobody is reading over its shoulder. The root service trusts a password it published in its own source, and a menu it thought nobody would read past. Not one rung needed a memory-corruption bug. Each one needed only the rung below to be standing on it.

Two things save you time if you know them going in. The box scatters decoys. The same dump tool will happily return hardcoded fake passwords and fake tokens if you ask for `passwords` or `tokens`, and you can burn an afternoon trying them as logins. Only the `ssh_keys` target reads a real file. And the whole website on port 80 is scenery, no routes and no vhosts, so do not fuzz it for a second day. The entire machine is the MCP stack. Everything else is paint.

## 0x08 · the honest caveat

DevHub is four services trusting the wrong thing four times, and the four failures are worth naming because you will meet every one of them on a real network.

The foothold is a debug tool left facing the internet. An inspector is powerful on purpose, because it is meant to sit on a developer's own laptop where the only person who can reach it is the developer. Bind it to every interface with no password and its power becomes everyone's. The tool did nothing wrong. Someone pointed it the wrong way.

The middle two are the same disease, a secret left somewhere it can be read. A token on a command line and a key in a source file are both just secrets written where the wrong reader can see them. The command line is world-readable through `/proc`. The source is readable by anyone the file permissions forgot about. Neither is a clever exploit. Both are a note left on the wrong desk.

And the egress filter deserves the same sit-down it got on every box that tries it. Dropping outbound traffic genuinely kills the lazy reverse shell, and against a lazy attacker that is a win. But data does not only leave through a shell you open. It leaves through any channel the target already agreed to show you, and a debugging inspector whose entire job is to read tool metadata back to the caller is a channel held open by design. Silence on the phone line means nothing when the intruder can write on a sign you already promised to read aloud. Egress filtering buys time. It is not a wall.

## 0x09 · outro

```
the inspector ran whatever slip you fed it.
the box would not speak, so you made it hold the answer up to the glass.
your own name went on the visitor list and the door stopped asking.
a token rode out in the open on a process list.
a root service published its password and hid its most dangerous door behind a curtain.

silence on the wire is not silence on disk. cut the egress, they write on the sign you already read.

never trust the slip. never print the key. wear black.

                                                            EOF
```

<!-- seal:end -->

---

*HTB: DevHub, a medium Linux box about debug tools left facing the street, secrets left where the wrong reader can see them, and why egress filtering is a delay and not a wall.*
