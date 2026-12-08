---
layout: post
title: "The Key That Shipped in the Browser"
subtitle: "HTB MakeSense, where a theme ships its own encryption key to every browser, a review bot lends you its admin hands, and root learns to read a shell off a picture you painted for it"
date: 2026-07-14 12:00:00 +0000
description: "HTB MakeSense walkthrough. A medium Linux box where a client-side AES key, an unlocked headless-Chrome debug port, and a root OCR service chain to root."
image: /assets/og/makesense.png
tags: [hackthebox, writeup]
---

MakeSense hands you its own key on the way in. The site encrypts your messages with real crypto and then ships the key to every browser that loads the page, which is the same as shipping no key at all. From there the box becomes a relay of borrowed hands. A bot lends you its admin session, a browser lends you its account, and a service that reads pictures out loud lends you root. The machine talks to no one on the outside, so every answer has to come back through a door it left open by design. You stop expecting it to call, and you start reading the notes it leaves in rooms you can walk into.

```
        m a k e s e n s e            (medium · linux)
        =========================
        the lock is real.    the key is in your pocket.
        you write the note.  a bot signs it as admin.
        you draw a shell.    root reads it out loud.
                        |
                        v
        the wire is cut, so nothing calls home.
        every answer comes back through a door
        the box agreed to leave open.
                                              . . .
```

MakeSense has retired. The full chain, from a forged encrypted blob to a root shell drawn as a picture, follows below.

<!-- seal:body -->

## 0x01 · two ports and a wordpress skin

MakeSense answers on two ports and keeps its most interesting room out of sight.

```
PORT    STATE SERVICE VERSION
22/tcp  open  ssh      OpenSSH 9.6p1 Ubuntu
443/tcp open  https    Apache 2.4.58 (Ubuntu)
```

Port 80 is filtered, so 443 is the whole front. It is a WordPress site dressed in a custom theme called webagency, an "Agency LLC" brochure. The REST API is open and a little too helpful. Ask it for the user list and it hands back an admin account whose profile link points at `http://localhost:8000`, a service you have no way to reach from outside.

That is the receptionist telling you the boss has a private line in the back. You cannot dial it yet, but now you know the real business happens on the inside, behind a door you have not found. Pin the theme, because a custom theme is custom code, and custom code is where the mistakes live.

## 0x02 · the key that shipped in the browser

The theme has a voice-call gimmick. You record a message, your own browser transcribes it with Whisper, and the theme encrypts the transcript before it gets stored. Real crypto, AES-GCM. The problem is not the lock. It is where the key is kept. The key is written into the JavaScript that the server hands to every visitor who loads the page.

Picture a diary with an excellent lock and the key taped to the cover. The lock works exactly as designed. It protects nothing, because everyone who picks up the diary also picks up the key. A secret shared with every browser is not a secret, it is an announcement.

```
// shipped to the browser inside the theme JS
const ENCRYPTION_KEY = '[ the hardcoded AES key ]';   // "must match server-side"
```

So you do not attack the crypto. You use it. You hold the key, which means you can forge a perfectly valid ciphertext that says whatever you want. Seal a message with the box's own key and the box decrypts it and believes it, because as far as it can tell the message came from its own front end.

And what you seal is a script tag. The admin dashboard renders the stored transcript back into the page without escaping it, wrapping it in `nl2br` and echoing it raw. User text printed as raw HTML is the oldest wound on the web. Whatever you write into that field is not displayed, it is executed. Stored XSS, delivered through a lock you were handed the key to.

```
plaintext you seal with the key:
{ "transcription": "[ a <script> that talks to wp-admin ]", "summary": "..." }

-> POST submit_contact_form   =>  post_id
-> POST save_voice_results    { nonce, post_id, encrypted_payload = your forged blob }
```

But a script does nothing with no one to run it, and that is the second half of the trick. A review bot logs into the dashboard every minute and opens each new submission in a real browser. Your script runs inside that session. You have borrowed the administrator's hands without ever learning the password.

One detail shapes everything after. The box drops outbound traffic, so your script cannot phone home to tell you it worked. You are blind. So you make the script do its work same-origin and prove itself by its result. It reads the create-user nonce off the new-user page and posts a fresh administrator into existence.

```
// runs as the review bot, entirely inside the site:
scrape _wpnonce_create-user from /wp-admin/user-new.php
POST /wp-admin/user-new.php  ->  create administrator [ a login + password you pick ], role=administrator
```

You never see a callback. You simply try to log in as the user the script was told to create. If the login takes, the bot fired. The login is the oracle. It is knocking on a soundproof door. You cannot hear anyone answer, but you can watch to see whether the thing you asked for got done. In a house with the phone line cut, you stop waiting for it to call and start checking whether your instruction was carried out.

## 0x03 · a plugin is just code you hand over

Being a WordPress admin is not a shell, but it is one short step from one. Theme file editing is locked down on this box. Plugin upload is not.

A plugin is nothing more than PHP that WordPress agrees to set down inside its own web root. You do not even have to switch it on. Upload a zip with a small PHP file in it, and that file is now sitting at a URL you can hit, running as the web server. WordPress unpacks the code you handed it and places it in a room it serves to the public, no questions asked.

```
zip a one-file plugin holding [ a tiny PHP command-runner ]
POST update.php?action=upload-plugin        (no activation needed)
GET  /wp-content/plugins/sh/sh.php?c=id      =>  uid=33(www-data)
```

The payload stays on your own machine. The shape is all you need to keep. A field that accepts a file, and a server that will run whatever the file contains.

## 0x04 · the password that was also the config

www-data can read the site's own configuration, and configuration is where secrets go to be forgotten. `wp-config.php` still names the database user and its password in plain text.

```
wp-config.php  =>  DB_USER     = 'walter'
                   DB_PASSWORD = '[ the database password ]'
```

That password was only ever meant to open the database. But people reuse passwords the way they reuse a single key for the front door, the shed, and the car, because carrying five keys is a nuisance. The database password is also walter's login on the machine itself.

```
ssh walter@<target>          # password lifted straight out of wp-config
cat ~/user.txt
████████████████████████████████
```

## 0x05 · the browser that left its door unlocked

That review bot from earlier is still running, and up close it is a headless Chrome someone started carelessly. Chrome, when asked, opens a remote-control channel called DevTools, the same protocol a debugger speaks. On this box that channel is open with no password at all, listening on localhost. It only wanders between ports because a cron job restarts the browser every minute and it lands on a fresh high port each time.

An open DevTools socket is a remote control for the browser, and through the browser, for the account it runs as. That account is a user named admin. So find the live port and pick up the remote.

```
ss -tln  ->  a 5-digit 127.0.0.1 port
GET /json/version   (the response carrying "Browser" is Chrome)
open its webSocketDebuggerUrl   # suppress the Origin header, Chrome refuses it otherwise
```

Two moves win the account. First you make the browser read files for you. You open your own tab so the bot flipping through pages does not knock you loose, point it at a `file:///` path, and ask for the text of the page. A browser aimed at a folder prints the folder. Aimed at a file, it prints the file. You are reading admin's disk through admin's own eyes.

Then you make the browser write. Chrome saves downloads as the user it runs as, and it saves them wherever you tell it. So you serve a file through the www-data shell, label it so Chrome treats it as a download named `authorized_keys`, aim Chrome's download folder at admin's `.ssh` directory, and send the browser to fetch it.

```
serve [ your SSH public key ] with header:
  Content-Disposition: attachment; filename=authorized_keys
Browser.setDownloadBehavior   downloadPath = /home/admin/.ssh
Page.navigate to the file     ->  Chrome writes /home/admin/.ssh/authorized_keys as admin
```

It is like handing a valet a sealed note and pointing at the drawer to file it in. The valet holds keys to rooms you do not, and he does exactly what the note says without reading it. You bend where his hand goes, and he files your key inside admin's own lock.

```
ssh admin@<target>
```

## 0x06 · the words root learned to read

One process runs as root that has no business doing so. A tiny PHP web server on `127.0.0.1:8001`, kept alive by a root loop, serving an OCR tool out of a folder under root's home. It asks for a password before it lets you in, and the password is walter's again, the same string from the config file, wearing its third hat.

The tool does something quaint. You hand it a picture, it runs Tesseract to read the words in the image, and it saves the words it read into a file. Two facts turn that into a root shell. The folder it saves into sits inside the same folder the web server serves. And the filename you choose keeps its extension.

```
$filename = basename($_POST['filename']);
$filename = preg_replace('/[^a-zA-Z0-9._-]/', '_', $filename);   // dots survive
file_put_contents($saveDir . '/' . $filename, $outputText);       // saved under the web root
```

So you have a file the server will run, whose name you pick, whose contents are whatever Tesseract read off your picture, written by root, dropped into a room the server executes on request. You do not upload code. You draw it. You render valid PHP as a crisp picture of text, clean enough that the machine reading it makes no mistakes, and let root transcribe your picture into a live PHP file.

It is a strange kind of smuggling. The guard searches every package for code and waves through pictures. So you paint your instructions as a picture of themselves. He looks, sees only an image, and reads it aloud into the one microphone wired straight to root.

OCR is fussy, so you tune the image the way you tune anything that has to survive the physical world. It reads underscores as spaces, so you avoid them. It sprinkles harmless spaces near punctuation, which PHP forgives. You upscale and sharpen until a second reader agrees every character is legible, before you ever submit.

```
1. stage [ the real root payload ] somewhere world-readable, e.g. under /tmp
2. render a tiny PHP loader as a clean PNG and POST it as the canvas image
   (hold the session cookie, the OCR job is bound to it)
3. POST { ocr_id, filename = p.php, save_output }  ->  written to the OCR web root, as root
4. GET /saved/p.php  (with the same password)      ->  it runs as root
```

The loader's only job is to pull in the real payload from where you left it, so the picture has to carry a few careful characters instead of a whole exploit. Root reads them, writes them, and then runs them for you.

```
uid=0(root)
cat /root/root.txt
████████████████████████████████
```

## 0x07 · the honest caveat

MakeSense is five small acts of trusting the wrong side of a line, and not one of them is a memory bug.

The first two are the same mistake in different coats. A key shipped to the browser is not a secret, it is a public notice, and encryption keyed on a public notice guards nothing. And user text echoed into a page as raw HTML has been the same wound since the first guestbook. The theme committed both at once, which is how a forged blob became someone else's admin session.

The egress filter is the part worth sitting with, because it is a real defense that still lost. Cutting outbound traffic genuinely kills the lazy reverse shell and the easy callback, and against a lazy attacker it wins. But it does not blind you. It only makes you patient. Every step here reported back through a door the box holds open on purpose. A login that either works or does not. A page the browser will read aloud. Silence on the wire is not silence. It only means the answer comes out somewhere else.

And the last three are the quiet organizational failures that own more real networks than any exploit. One password doing three jobs, from database to SSH to an OCR realm, so cracking it once cracked everything. A debug channel left unlocked on a browser that runs as a real user. A convenience service left running as root, writing files into a folder it also serves to the world. None of them needs a CVE. Each one needed someone to decide it was fine for now.

## 0x08 · outro

```
the key shipped in the browser, so you forged the lock yourself.
the page ran the words you sealed into it, and a bot signed them as admin.
a plugin is just code you hand over, so the server ran yours.
one password wore three hats, and every door answered to it.
a browser left its debug door open, so you filed a key through it.
root learned to read a picture, and read your shell out loud.

they cut the wire, so every answer came back through a door left open on purpose.

never ship the key. never print the input. never run as root for convenience. wear black.

                                                            EOF
```

<!-- seal:end -->

---

*HTB: MakeSense, a medium Linux box about client-side secrets, the illusion of silence, and every door that answers to one reused key.*
