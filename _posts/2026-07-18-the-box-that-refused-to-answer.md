---
layout: post
title: "The Box That Refused to Answer"
subtitle: "HTB Silentium, where a staging server hands back the key it was asked to hide, a config field runs the words you type into it, and the machine cuts its own phone line so you make it leave notes in the lobby instead"
date: 2026-07-18 12:00:00 +0000
description: "HTB Silentium walkthrough. An easy Linux box named after silence: it drops all outbound traffic and swallows every error, so the whole game is smuggling proof and secrets out the one door it left open."
image: /assets/og/silentium.png
tags: [hackthebox, writeup]
---

Silentium is a box that has learned to keep its mouth shut. You get code execution early and it does you almost no good, because the machine will not call you back, will not tell you whether anything worked, and answers every question with the same bland non-answer. It is named for silence and it earns the name. The whole box is a lesson in what you do when the target has cut its own phone line and you still need to hear the truth come out of it. You stop asking it to speak, and you start making it leave notes in rooms you are already allowed to walk into.

```
        s i l e n t i u m            (easy · linux)
        =========================
        you knock.            the box hears you.
        you ask it to speak.  the box says nothing.
        you ask it to call.   the line is dead.
                        |
                        v
        so you stop asking, and you make it
        write the answer on a wall you can see.
                        |
                        v
        every lock here is somebody trusting a label,
        a config field, or a copied password to be
        exactly the harmless thing it claimed to be.
                                              . . .
```

Silentium has retired. The full chain, from the staging door to root, follows below.

<!-- seal:body -->

## 0x01 · two ports and a staging door

Silentium answers on two ports and volunteers almost nothing.

```
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 9.6p1 Ubuntu
80/tcp open  http    nginx 1.24.0 (Ubuntu)
```

Port 80 bounces you to `silentium.htb`, a flat little lending-company brochure with nothing to click that bites back. The real estate is somewhere else, so you fuzz for virtual hosts, the trick where one IP quietly serves several sites and only hands you the right one if you ask for it by name.

```
gobuster vhost -u http://silentium.htb --append-domain -w <subdomain wordlist>
=> staging.silentium.htb
```

That staging host is a different animal. It is Flowise, a drag-and-drop builder for AI agent pipelines, and it tells you its own version if you just ask.

```
GET /api/v1/version   =>   {"version":"3.0.5"}
```

Pin that number. A staging box running a named version of a young, fast-moving app is a box telling you where its unpatched holes are. Flowise 3.0.5 has two, and they stack.

## 0x02 · the reset that told on itself

The way in is the password-reset flow, and it fails in the most human way a login can. You hit `forgot-password` with an email, and instead of quietly mailing a reset link somewhere you cannot see, the server hands the entire user record straight back to you in the response. The reset token is sitting right there in it (CVE-2025-58434).

Picture walking up to a hotel desk and saying you lost your room key. The clerk is supposed to mail a new one to the address on file. Instead they read the new key code aloud across the counter, along with your name, your room number, and the whole guest file. You never needed the mailbox. You just asked.

```
POST /api/v1/account/forgot-password
{ "user": { "email": "ben@silentium.htb" } }

=> { "user": { "name":"admin", "tempToken":"[ the reset token, handed right back ]", ... } }
```

You take that token and set the password to whatever you like. One quirk worth knowing so you do not talk yourself out of a win. The reset endpoint answers with a 500 and a grumble about a transaction that never started, but the reset applies anyway. The error is cosmetic. Log in and you are the admin.

```
POST /api/v1/account/reset-password
{ "email":"ben@silentium.htb", "token":"[ token from above ]", "password":"[ your new password ]" }

POST /api/v1/auth/login    =>   200, org-admin
```

One thing that trips people here. Flowise checks two things to believe you, a JWT cookie and a session cookie, and it wants both together because the token strategy leans on the session to know who you are. So carry a persistent cookie jar through every request. Send one without the other and the app treats you like a stranger again.

## 0x03 · a function that ran your words

Admin is not a shell. The shell comes from a second bug in the same app, and it is the oldest mistake in the book wearing new clothes.

Flowise has a Custom MCP node, and one of its fields takes a chunk of server configuration. Under the hood that field does not get parsed as data. It gets fed to JavaScript's `Function()` with a `return` glued in front, which means whatever you type is not described, it is executed (CVE-2025-59528).

Think of a rental form with a box that says describe your car. You are meant to write down a make and model. This clerk instead takes whatever you wrote and drives it. Write down a real car and nothing looks wrong. Write down an instruction and the clerk carries it out. The fix is the same as it has always been. Never let a value a stranger controls cross the line from text into code.

So you hand it a self-contained expression that reaches for the child-process module and runs a command. It has to be valid JavaScript, so you wrap it as an expression that calls itself and returns a number, keeping the parser happy while the real work happens in the middle.

```
POST /api/v1/node-load-method/customMCP    (carry the token + session cookies, header x-request-from: internal)
{ "loadMethod":"listActions",
  "inputs":{ "mcpServerConfig":
    "(function(){ [ require child_process, run your command ]; return 1; })()" } }
```

And here Silentium starts living up to its name, because the response tells you nothing. Whatever happens inside, the endpoint always answers with the same bland no-actions-available line. Exceptions get swallowed whole. You cannot read success off the reply.

## 0x04 · the box that refused to answer

This is the heart of the box and the reason for the name. You have code execution and no way to hear back from it.

First, the obvious move fails. A reverse shell asks the target to phone home to you, and every one of those calls hangs until it times out, on every port you try. The box has had its outbound line cut. Its firewall drops egress, so it can hear you knock but it cannot call out. Before you blame yourself, verify your own listener with a quick local hit so you know the catcher is not the broken part. It is not. The box simply will not talk back the normal way.

So how do you even confirm the code ran, when the reply is a lie and the box will not call you? You measure time. You tell it to stand perfectly still for six seconds, and you watch your own request.

```
mcpServerConfig => (function(){ [ sleep for 6 seconds ]; return 1; })()
# request hangs ~6s  ->  it obeyed. instant reply  ->  it did not.
```

It is knocking on a soundproof door. You cannot hear anyone say yes, but if you knock and then count six full seconds before the latch turns, you know someone inside heard you and did exactly what you asked. The pause is the proof.

Now the real problem. You can run commands but you cannot see their output, and the box will not send it to you. So you make it write the answer somewhere you are already allowed to look. The one door left wide open is the website on port 80, and a web server is just a program that reads files off disk and hands them to whoever asks. So you have your command dump its output into the folder that Flowise serves its front-end from, then you stroll up the front door and read it like any other page.

```
# via the code-eval, drop output into the served static directory:
[ run: env  >  <the front-end build folder>/pwn.txt ]

# then read it straight off the open web port:
curl --resolve staging.silentium.htb:80:<target> http://staging.silentium.htb/pwn.txt
```

The silence never mattered once you stopped asking the box to speak and started having it leave notes in a room you could walk into.

What comes back is the container's environment, and that is the whole game. The code has been running as root, but root inside a Docker container (`flowiseai/flowise:3.0.5`), a sealed room with no SSH of its own. The way out is not a shell. It is a secret written on the wall of that room.

## 0x05 · the password that lived in a label

The environment dump carries the host's own SSH password, sitting in plain sight as a config value.

```
FLOWISE_USERNAME=ben
SMTP_PASSWORD=[ the host user's SSH password, reused here as a mail cred ]
```

Someone wired the container up with a mail password and, as people do, reused a password they already had. That password is `ben`'s login on the actual host. The container was a locked room, but the house key was taped to the inside wall, and the same key opens the front door.

```
ssh ben@<target>          # password from SMTP_PASSWORD above
cat ~/user.txt
████████████████████████████████
```

You are finally a real user on the real machine, and the whole pivot came from one secret that was allowed to sit in a label.

## 0x06 · the git server wearing root's coat

Look at what is running and one process wears a coat that does not fit.

```
ps aux | grep gogs   =>   root  /opt/gogs/gogs/gogs web
ss -lntp             =>   127.0.0.1:3000 flowise   127.0.0.1:3001 gogs
```

Gogs, a lightweight self-hosted git server, is running as root and listening only on localhost. A git server running as root is a root-owned program that writes files wherever you tell it to, and that is a privilege-escalation primitive if you can aim it (CVE-2025-8110). One note so you do not waste an hour. On this host Gogs is on 3001, because Flowise already took 3000. Do not trust a port you read in someone else's write-up.

The lever is a symlink. Git will happily track a symlink as a file in your repo, and Gogs, writing as root, will follow that symlink when you push new contents to it. So you make a repo, put a symlink in it that points at root's sudoers folder, and then use the API to write through the symlink. Root does the writing for you.

It is like handing the building superintendent, who carries every key in the place, a sealed note that reads put this letter wherever this string points. You bend the string so it points into the vault, and the superintendent, following orders, files your letter inside.

The dance, start to finish.

```
# 1. register a user (the signup is captcha-gated; solve it by viewing /captcha/<id>.png, not by OCR)
# 2. mint an API token  ->  POST /api/v1/users/<user>/tokens   (basic auth is accepted here)
# 3. create a repo with auto_init false, clone it, and push a symlink:
git clone http://<user>:<pass>@127.0.0.1:3001/<user>/<repo>.git
ln -s /etc/sudoers.d/ben malicious_link
git add malicious_link && git commit -m x && git push origin HEAD:master

# 4. write THROUGH the symlink via the contents API; root does the write:
#    content = base64 of  ->  ben ALL=(ALL) NOPASSWD: ALL
PUT /api/v1/repos/<user>/<repo>/contents/malicious_link
    { "message":"x", "content":"[ base64 of the sudoers line ]", "branch":"master" }
```

Root has now written a rule that says `ben` can run anything as root without a password. Cash it.

```
sudo -l                    # ben may run (ALL) NOPASSWD: ALL
sudo cat /root/root.txt
████████████████████████████████
```

## 0x07 · the honest caveat

Silentium is five small acts of misplaced trust wearing an intimidating name, and not one of them is memory corruption.

The reset leak and the code-eval are the same disease twice. Both hand a stranger something they should never touch, once by reading a secret aloud in a response, once by running a config field as live code. A password-reset flow exists to move a secret to a place only the real owner can reach. The moment the secret comes back in the reply, the flow has become the leak. And a configuration field is supposed to be inert description. The moment it can give an order, you have rebuilt command injection in a costume.

The egress filter is the part worth sitting with, because it is a real defense and it still lost. Dropping outbound traffic genuinely kills the easy reverse shell, and against a lazy attacker it wins. But data does not only leave through a shell. It leaves through any door the box already holds open, and this box held its own website open by design. Silence on the phone line means nothing if the intruder can scribble on a wall you have already agreed to show the public. Egress filtering buys time. It is not a wall.

And the last two, the reused container secret and the root-owned git server, are the quiet organizational failures that own more real networks than any exploit. A password copied from one place to another turns a sealed container into a doorway. A convenience service left running as root turns a file write into a crown. Neither needs a CVE. Both need someone to have said this is fine.

## 0x08 · outro

```
the reset read the new key aloud instead of mailing it.
the config field ran the words you wrote into it.
the box cut its own phone line, so you had it leave notes in the lobby.
a password taped to the container wall opened the front door.
a git server wearing root's coat filed your rule into the vault.

silence on the wire is not silence on disk. cut the egress, they write to the window.

scrub the reply. never run the label. wear black.

                                                            EOF
```

<!-- seal:end -->

---

*HTB: Silentium, an easy Linux box about egress filtering, the illusion of silence, and the secrets people leave sitting in labels.*
