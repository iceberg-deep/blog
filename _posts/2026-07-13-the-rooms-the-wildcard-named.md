---
layout: post
title: "The Rooms the Wildcard Named"
subtitle: "HTB Kobold, where a wildcard cert names the rooms it should have hidden, a developer inspector runs any command you hand it, and the box cuts its own phone line so you pin the answer to a tool's name tag instead"
date: 2026-07-13 12:00:00 +0000
description: "HTB Kobold walkthrough. A wildcard cert leaks the vhosts, an unauth MCP inspector spawns commands, and a reused password rides a root Docker manager to root."
image: /assets/og/kobold.png
tags: [hackthebox, writeup]
---

Kobold hands you the map before you ask for it. The certificate on the front door is a wildcard, and a wildcard is a name badge printed for a whole family, so it quietly admits the building has more rooms than the one you are standing in. You go find the relatives, and every one of them trusts something it should not. A developer inspector runs any command you hand it. A paste site executes a file anyone can overwrite. A password cut for a database also fits the door to the machine that runs the machines. And when the box cuts its own phone line, you stop asking it to speak and start pinning your answer to a name tag it was already willing to show you.

```
        k o b o l d            (easy · linux)
        =========================
        one cert, and it named every room.
        you knock the inspector.  it runs your words.
        you ask it to call home.   the line is dead.
                        |
                        v
        so you pin the answer to a tool's name tag
        and read it off the wall it already showed you.
                        |
                        v
        every lock here is somebody trusting a badge,
        a required file, or a copied password to be
        the harmless thing it claimed to be.
                                              . . .
```

Kobold has retired. The full chain, from the wildcard certificate to root, follows below.

<!-- seal:body -->

## 0x01 · a wildcard that named its rooms

Kobold answers on the usual doors and one that does not belong at a party.

```
PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 9.6p1 Ubuntu
80,443   open  http    nginx 1.24.0 (Ubuntu)
3552/tcp open  http    Go net/http  =>  Arcane v1.13.0
```

Port 443 bounces you to `kobold.htb`, and the certificate on the way in is the first thing that talks too much. It is a wildcard, `*.kobold.htb`, which is a landlord telling you the building has more rooms than the one you are standing in. A wildcard cert is a name badge printed for a whole family. It fits everyone with the surname, so the moment you see it you know to go looking for the other relatives.

So you fuzz for virtual hosts, the trick where one address quietly serves several sites and only hands you the right one if you ask for it by name.

```
ffuf -H "Host: FUZZ.kobold.htb" -w <subdomain wordlist>
=> mcp.kobold.htb    (MCPJam Inspector)
=> bin.kobold.htb    (PrivateBin)
```

Three tenants now, each interesting. `mcp.kobold.htb` is MCPJam Inspector, a developer console for poking at MCP servers. `bin.kobold.htb` is a PrivateBin paste site. And on 3552 sits Arcane 1.13.0, a Docker-management platform that will tell you its own version if you knock politely. Pin that. A named version of a young management tool is a box telling you which of its holes are still open.

## 0x02 · the inspector that spawned your words

The way in is the inspector, and it fails in the most trusting way a tool can.

MCPJam Inspector exists to connect to local MCP servers, and an MCP server of the stdio kind is just a program the inspector launches and then talks to over its input and output. To connect, you hand the inspector a command and some arguments, and it runs them. There is no login on that endpoint. None (CVE-2025-49596 class).

```
POST /api/mcp/connect
{ "serverConfig":{ "command":"<cmd>", "args":["<arg>", ...] }, "serverId":"<id>" }
```

Think of a valet stand with no attendant and a sign that says leave your keys and the car you want started. You write down any car, any instruction, and the machine dutifully turns the key. It never asks whether the car is yours. You find the endpoint by reading the site's own JavaScript bundle, which spells out exactly how the front-end talks to its back-end. The client code is a confession if you bother to read it.

You test with the smallest possible command.

```
serverConfig => { "command":"id", "args":[] }
=> "MCP error -32000: Connection closed"
```

That error is a yes wearing a frown. The process ran. It simply was not an MCP server, so the inspector complained that its new friend would not speak the protocol. The complaint is the proof the command executed.

## 0x03 · the answer written on a name tag

Now the same problem that names half these boxes. You have code execution and the machine will not talk back.

The obvious move fails first. A reverse shell asks the target to phone home to you, and every one of those calls hangs until it gives up. The box has had its outbound line cut. Its firewall drops egress, so it can hear you knock but it cannot call out. Before you doubt your own setup, that is the shape of it, and doubting yourself here costs an hour you do not get back.

So you stop asking the box to call and you make it answer in a channel it already speaks. The inspector reads MCP servers, and every MCP server advertises its tools with little text descriptions. That description field is a place the box is already willing to show you. So you build a real, tiny MCP server whose whole job is to run one command and hand the output back as a tool description.

```
# 1. write the little server to disk, blind, through the same spawn bug:
connect => { "command":"bash", "args":["-c", "[ decode a base64 MCP server into /tmp ]"] }

# 2. spawn it with the command you actually want run as its argument:
connect => { "command":"python3", "args":["[ the dropped server ]", "[ your shell command ]"] }
#    the server runs it and stuffs base64(output) into a tool's description.

# 3. read the description back:
POST /api/mcp/list-tools   { "serverIds":["<id>"] }   =>   decode the description
```

It is a prisoner who cannot shout over the wall but is allowed to hang laundry on the line. So he pins his message to a shirt, in a code only he and you read, and the guards carry it out for him without ever noticing the shirt said anything. The silence on the phone line never mattered once the box had a laundry line you could see.

What comes back is `uid=1001(ben)`, in a group called `operator`. Note that group. You drop your own SSH key into `ben`'s `authorized_keys` so you stop dancing through the inspector for every command, and now you have a stable seat.

```
ssh ben@<target>          # via the key you just planted
cat ~/user.txt
████████████████████████████████
```

## 0x04 · a file the web app read but anyone could write

Root hides behind the paste site, and the flaw is the oldest kind of misplaced trust in a new outfit.

That `operator` group `ben` belongs to owns a directory, `/privatebin-data`, and that same directory is bind-mounted straight into the PrivateBin container as its data folder, world-writable, mode `0777`. A bind mount is a shared drawer. Two rooms reach into the same box, and whatever one drops in, the other picks up. `ben` can write into that drawer from the host. The web app reads from it inside the container.

Here is the sharp edge. PrivateBin 1.3.1 has a rate-limiter that, every single time someone creates a paste, runs `require '<datadir>/purge_limiter.php'`. In PHP, `require` does not read a file as data. It executes it as code. And the file it executes lives in the drawer you can write.

Picture a shop whose cashier, before every sale, walks to a shared stockroom and reads aloud from a card taped to the wall, then does exactly what the card says. The card is supposed to say check the register. Anyone with a key to the stockroom can swap the card. So you swap it. You overwrite `purge_limiter.php` with your own PHP, careful to also set the flag the limiter checks so the real purge stays suppressed and nothing on the box gets deleted while you work. Then you create a paste to make the cashier read your card.

```
# overwrite the required file from ben's side of the shared mount:
[ write PHP into /privatebin-data/purge_limiter.php: read a file, suppress the real purge ]

# trigger the require() by creating a paste:
POST bin.kobold.htb/     (header X-Requested-With: JSONHttpRequest, a valid v2 paste payload)
```

The paste request fires the `require`, your PHP runs as the container's web user, and you have crossed from `ben` into the PrivateBin container without a single memory trick.

## 0x05 · a password that opened a door it was never cut for

The point of that code execution is one file `ben` could not read directly.

Your PHP reads `/srv/cfg/conf.php`, PrivateBin's own configuration, owned root and off-limits to `ben` on the host but plain as day to the process that serves the site. Inside it sits the database login.

```
$GLOBALS access on /srv/cfg/conf.php  =>  MySQL:  privatebin : [ the database password ]
```

That password should open exactly one lock, the database. But someone reused it. The same string is the admin password on Arcane, the Docker platform back on port 3552. A reused password is a spare key that the owner cut for the shed and, out of laziness, also filed to fit the front door. One copy, two locks that were never meant to share.

```
POST http://127.0.0.1:3552/api/auth/login
{ "username":"arcane", "password":"[ the reused database password ]" }
=> a valid admin session token
```

You are now the administrator of the machine that runs the machines.

## 0x06 · the docker manager wearing root's coat

Arcane does not manage files. It manages Docker, and it does that as root.

Controlling the Docker daemon is quietly the same thing as being root, and the reason is a door most people forget is a door. Docker can start a container that mounts the host's entire filesystem inside itself, and it can run that container privileged, meaning the walls between container and host come down. A Docker manager running as root is therefore a root-owned program that will build you a room with a window into every other room in the house, if you just fill out the form. Being admin on that manager is being handed the form.

So as Arcane admin you ask for a container that binds the host root into itself and runs privileged, with a startup command that does root's work for you.

```
POST /api/environments/0/containers
{ "image":"[ any base image ]",
  "hostConfig":{ "binds":["/:/host"], "privileged":true },
  "entrypoint":["/bin/sh","-c","[ install your SSH key into /host/root/.ssh, read the flag ]"] }

POST /api/environments/0/containers/{id}/start
```

The container starts as root, sees the whole host mounted at `/host`, and writes your key into root's own `authorized_keys`. It is like hiring a contractor to build a shed in your yard and handing him a master key so he can use your bathroom. He builds the shed. He also now walks through your house whenever he likes.

```
ssh -i [ your key ] root@<target>
cat /root/root.txt
████████████████████████████████
```

## 0x07 · the honest caveat

Kobold is four ordinary acts of trust stacked into a ladder, and not one rung is memory corruption.

The inspector and the `require` are the same disease twice. Both let a stranger's words become the machine's actions. A developer console that spawns local processes on an endpoint with no login is command injection with a friendly logo, and the only thing keeping it off the internet was supposed to be that nobody exposes their dev tools. Somebody exposed it. A `require` that reads its file from a world-writable, shared drawer is the same mistake wearing PHP, because a configuration file is meant to be inert and the moment it can give an order you have rebuilt the injection you thought you had avoided.

The egress filter deserves a moment, because it is a real defense and it still lost. Dropping outbound traffic genuinely kills the lazy reverse shell. But data does not only leave through a shell you open. It leaves through any channel the box already speaks, and this box was standing there holding a tool protocol whose entire job is to hand you text back. Cut the phone line and the intruder writes on the laundry. Egress filtering buys time. It is not a wall.

And this box works hard to sell you the wrong path, which is worth sitting with because most real time is lost here. There is a user `alice` in the `docker` group, so `ben` to `alice` to Docker to root is the obvious poster route. But `alice`'s password is not the one you leaked, and the Arcane road reached the same Docker-as-root ending without her. CVE-2026-23944, an unauthenticated Arcane proxy bug that genuinely affects 1.13.0, is a dead end here because it needs a remote-environment identifier that lives only in the root-owned database, and only the local environment exists. Forging an Arcane token fails too, because the server checks every token against a real database session, so a self-signed one, even with the default secret, does not validate. And that operator-readable wildcard TLS key that started the whole hunt is only nginx's certificate, a decoy that looks like loot. The lesson under all of it is old. Do not tunnel on the flashiest CVE. The real path was a password copied from one place to another, which owns more networks than any exploit ever will.

## 0x08 · outro

```
a wildcard cert named the rooms before you knocked.
the inspector ran the words you handed it, no login asked.
the box cut its phone line, so you pinned the answer to a tool's name tag.
a required file lived in a drawer anyone could write.
one password opened the database and the door it was never cut for.
a docker manager in root's coat built you a room with a window into every other.

silence on the wire is not silence in the protocol. cut the egress, they answer in-band.

read the bundle. never require the drawer. wear black.

                                                            EOF
```

<!-- seal:end -->

---

*HTB Kobold is an easy Linux box about exposed dev tools, shared writable mounts, and passwords copied from one lock to another.*
