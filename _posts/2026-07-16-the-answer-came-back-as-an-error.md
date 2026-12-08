---
layout: post
title: "The Answer Came Back as an Error"
subtitle: "HTB Reactor, where a single quiet React page hides a deserializer that builds a function out of your words, the box answers only when it fails so you make failure carry the loot, and a debugger left running as root turns one command into a crown"
date: 2026-07-16 12:00:00 +0000
description: "HTB Reactor walkthrough. A Next.js single-page app whose only door is the React Flight protocol: CVE-2025-55182 deserialization RCE, error-based exfil, and a root Node inspector."
image: /assets/og/reactor.png
tags: [hackthebox, writeup]
---

Reactor shows you one static page and dares you to find a second one. There is no login, no API, no hidden vhost, and that emptiness is the whole message, because when a modern React app has no routes to knock on, the door stops being a page and becomes the protocol underneath it. The way in is a bug in React itself, a deserializer that will build a running function out of a string you control. The clever part is not the code execution, it is how you hear back from it. The box will not phone home, so you phrase your request as something the framework has to refuse, and it prints your answer inside its own error. From there it is a reused password sitting unsalted in a file and a debugger someone forgot to switch off.

```
        r e a c t o r            (medium · linux)
        =========================
        one page.  no routes.  no forms.
        so the door is the protocol, not a path.
                        |
                        v
        you hand it data.  it builds a function.
        you ask for output. the box stays quiet.
        so you make it fail, and read the failure.
                        |
                        v
        every lock past that is somebody trusting
        an unsalted hash, a reused password, or a
        debug flag to be the harmless thing it looked like.
                                              . . .
```

Reactor has retired. The full chain, from the one quiet page to root, follows below.

<!-- seal:body -->

## 0x01 · two ports and a single quiet page

Reactor answers on two ports and shows you almost nothing worth clicking.

```
PORT     STATE SERVICE VERSION
22/tcp   open  ssh     OpenSSH 9.6p1 Ubuntu
3000/tcp open  http    Next.js (React app "ReactorWatch")
```

Nmap could not name the thing on 3000. It guessed `ppp?` and gave up, but the response headers give it away. `X-Powered-By: Next.js`, a `Vary` line full of `Next-Router` fields, and a single prerendered HTML page. This is a Next.js app, and the version numbers matter more than the page does. It is Next.js 15.0.3 running React 19.0.0.

You fuzz it the way you fuzz anything. Feroxbuster, route wordlists, a `Host:` header sweep for hidden vhosts. Every one of them comes back empty. There is no `/api`, no login form, no second page. Just the one static dashboard and its bundled JavaScript. That emptiness is the tell. When a modern React app has no routes and no forms, the door is not a page you have to find. The door is the protocol itself.

Pin those versions. A single-page app running a named, recent build of a fast-moving framework is a box telling you which framework bug to go read about.

## 0x02 · the form field that became a function

The way in is a bug in React itself, not in anything the app author wrote. It is CVE-2025-55182, and it lives in the part of React nobody looks at.

Modern React can render components on the server and stream them to your browser in a wire format called the Flight protocol. Server Actions ride that same channel. You trigger one by sending a POST to `/` with a `next-action` header, and the server deserializes whatever you send into the arguments of a server function. That deserializer is the whole game.

Think of it like a mailroom that accepts flat-pack furniture and assembles it before handing it over. You are supposed to ship it legs, a seat, and a back, and it builds a chair. The Flight parser here can be tricked into shipping instructions instead of parts. A crafted multipart body walks the deserializer up the prototype chain until a lookup that should return a helper function resolves to JavaScript's `Function` constructor instead, and a string you control becomes the body of a brand-new function the server runs on the spot. You did not describe a chair. You handed the mailroom a note that says build whatever the next line says, and the next line was a command.

```
POST /  (header  next-action: x)
multipart body => [ crafted Flight payload that pollutes the prototype
                    so a value lookup resolves to Function(),
                    and the injected string becomes the function body ]
```

Two things cost real time here, so know them going in. First, React 19.0.0 stable lays out its Flight fields differently from the experimental builds most public PoCs were written against. Point an experimental-build exploit at stable and it hangs or throws a 500 that means nothing. You need a payload built for the 19.0.0 through 19.2.0 field layout. Second, inside the function you have conjured, the usual `require` does not exist. You reach modules through `process.mainModule.require` instead. Small detail, total blocker if you miss it.

## 0x03 · the answer came back as an error

Here is the elegant part, and it is where Reactor quietly mirrors every box that ever cut its own outbound line. You have code execution, but how do you read the output.

The lazy answer is a reverse shell that phones home to you. The clean answer needs no callback at all. When your injected function throws, Next.js catches the exception and reports it, and if you make your command's output become the text of the error, the server prints your loot right back to you inside its own 500 response. You wrap the result in something the framework treats as a redirect error, a `NEXT_REDIRECT`, and the details you smuggle into it come straight back in the reply.

It is like slipping a note under a locked office door that reads please read this note aloud to the hallway. You never get inside the office and you never need the person to call you back. You just phrase your request so that the act of refusing it speaks your answer out loud. The error is the exfil channel.

```
run:  [ id ]   via the injected function, output wrapped in a NEXT_REDIRECT
=> the 500 response body carries back:  uid=999(node)  cwd /opt/reactor-app
```

You are `node`, uid 999, sitting in `/opt/reactor-app`, and this is the real host, not a container. No egress required, no listener, no waiting. The box answered by complaining.

## 0x04 · a password in a database next to the door

Code execution as the app user is not a home. You want a real login, and the app leaves one lying next to itself.

Two files in `/opt/reactor-app` do all the damage. The `.env` carries an internal alert host and a sensor API key. More useful, `reactor.db` is a plain SQLite file, and its `users` table stores passwords as bare MD5 hashes with no salt. Storing a password as unsalted MD5 is like locking a diary with a padlock whose combination is printed on the back. The algorithm has been reversible-at-scale for twenty years, and rockyou plus a laptop turns the engineer's hash into a plaintext password in seconds.

```
# read straight off disk through the RCE:
cat /opt/reactor-app/.env
sqlite3 /opt/reactor-app/reactor.db "select name,password from users;"
=> engineer : [ an unsalted MD5 hash ]

# crack it offline:
hashcat -m 0 [ the engineer hash ] rockyou.txt  =>  [ the cracked SSH password ]
```

The same password is the engineer's SSH login. Password reuse between the app's own user table and a real shell account is the whole pivot. You walk in the front door.

```
ssh engineer@<target>          # password recovered above
cat ~/user.txt
████████████████████████████████
```

One thing that will waste an hour if you let it. The engineer account is in the `lxd` group, which is the famous one-step-to-root escape everyone reaches for. It is a trap here. LXD is not actually installed. The `lxc` binary on this box is only the snap installer stub, and it hangs forever because the box has no way out to fetch anything. Do not trust a group name to mean the tool behind it is really there.

## 0x05 · the debugger left running as root

Look at what root is running and one process is holding a door open that should never be open in production.

```
ps aux | grep node
=> root  /usr/bin/node --inspect=127.0.0.1:9229 /opt/uptime-monitor/worker.js
```

That `--inspect` flag starts Node's debugger, the same one Chrome DevTools connects to when you step through server code. It speaks a protocol called CDP, and CDP has a method named `Runtime.evaluate` that runs any JavaScript you hand it inside the running process. There is no password on it. Anyone who can reach the port can type code straight into the program. And this program is running as root.

It is a nanny-cam that someone left in two-way-audio mode and never took off the wall. It was only meant for the developer to peek at their own process while debugging. But the microphone is live, it faces the whole room, and whatever you say through it, the process does. As root.

The catch is that the debugger only listens on `127.0.0.1`. You cannot hit it from your box, only from inside a session on the host, which is exactly what your engineer shell is. So you carry a tunnel through your own SSH connection to reach `localhost:9229`, speak just enough of the WebSocket handshake to open a CDP channel by hand (the box has no helper libraries for this, so you do it minimally and from memory), and send one `Runtime.evaluate`.

```
# from the engineer session, forward a local port to 127.0.0.1:9229 over ssh,
# then over a hand-rolled CDP/WebSocket client:
Runtime.evaluate =>  process.mainModule.require('child_process').execSync([ your command ])
# runs as root, because the inspected process is root
```

From there root is a formality. You have it run a command that gives you a stable way back in.

```
run as root:  [ copy /bin/bash aside and mark it setuid-root ]
# then from the engineer shell:
[ the copied bash, run with -p ]   =>   uid=0(root)
cat /root/root.txt
████████████████████████████████
```

Root came from a debug flag someone forgot to remove. No CVE, no exploit. A convenience left switched on.

## 0x06 · beyond root, the doors that went nowhere

Reactor spends a lot of your time on doors that look open and are not, so here is the map so you do not walk into the same walls.

The version numbers pull you toward CVE-2025-29927, the Next.js middleware-bypass everyone remembers, because 15.0.3 sits right in its range. It is a dead end on this box. The app has no middleware-gated route to bypass, so every variant of the `x-middleware-subrequest` header changes exactly nothing. The right bug was never the famous one. It was the deserializer.

The client bundle also carries a little routing bloom filter, a compact yes-or-no membership structure the router uses to guess whether a path exists before asking the server. It is tempting to reverse its hash and brute the route list offline. You can, and it tells you the app knows about precisely two paths, `/` and the not-found page. A bloom filter is a bouncer with a rough memory who can only ever tell you probably not on the list or maybe, and here the maybe pile had two names in it and neither helped. Interesting, useless.

The operational note that actually matters. A full template-scanner blast knocked this box offline hard enough to need a respawn. Whatever the worker process is doing, it does not survive being hammered. Enumerate it like it is fragile, because it is.

And the loot you do not need but should notice. The uncracked `administrator` MD5 was not in rockyou, so the app-admin login is still sitting there for anyone with a bigger wordlist. The `.env` sensor key and the internal `alerts.internal.reactor.htb` host would be a pivot on a box with more surface. Here they are just scenery, but on a real network that internal host is the next target.

Leave the box as you found it. The setuid bash you dropped for stable root is the one artifact worth removing on your way out.

## 0x07 · the honest caveat

Reactor is four failures of trust stacked neatly, and only the first one is a real exploit.

The React2Shell bug is the genuine article, a deserializer that let a stranger's data cross the line from description into code. That is command injection wearing a modern framework's clothes, and the lesson is the oldest one there is. A parser that builds objects from untrusted input must never be able to build a function from it. React shipped the patch. The box is a museum piece for a window that is already closing in the real world, which is exactly why it is sealed here until it retires.

The error-based exfil is worth sitting with, because it is the same trick the truly silent boxes teach, arrived at from the other side. There, the box refuses to speak and you make it write notes you can walk up and read. Here, the box speaks only when it fails, so you make failure carry your message. A defender who blocks outbound traffic to kill reverse shells has done real work and still loses this one, because the answer never left through a shell. It left through an error page the app was always going to return.

The last two are not exploits at all. They are the quiet organizational failures that own more machines than any CVE. A password stored as unsalted MD5 in a file sitting next to the web root, then reused as a real login. A debugger flag left burning in production, handing root to anyone already on the box. Neither needed a vulnerability. Both needed someone to have decided this is fine and moved on.

## 0x08 · outro

```
the version numbers named the bug before the page did.
a form field crossed the line from data into a function.
the box would not phone home, so you made its error speak.
a password sat unsalted in a file beside the door, and it was reused.
a debugger left running as root turned one command into a crown.

silence on the wire is not silence on disk. block the callback, they answer in the error.

read the version. never build a function from a stranger. wear black.

                                                            EOF
```

<!-- seal:end -->

---

*HTB: Reactor, a medium Linux box about deserialization, exfil through the error channel, and the debug flags people leave burning in production.*
