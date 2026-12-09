---
layout: post
title: "The PDF That Issued Orders"
subtitle: "HTB Bedside, where a font map becomes a command, a hidden dev server hands over a key, and a model checkpoint gives root one last instruction"
date: 2026-12-09 12:00:00 +0000
description: "HTB Bedside walkthrough. A crafted PDF reaches a vulnerable parser, a localhost esm.sh server exposes a developer key, and a MONAI checkpoint runs as root."
image: /assets/og/bedside.png
tags: [hackthebox, writeup]
---

Bedside asks for medical images and research documents so it can train a model. Give it a PDF and the document parser treats a font map as a file it should load. Give its trainer a checkpoint and the trainer treats an object inside that file as work it should do. Between those two bad decisions sits a development server that is invisible from the outside and happy to read a key from the host. The box is a stack of instructions dressed as data. Each time someone opens the next file, the file gets to give an order.

```
        b e d s i d e               (medium · linux)
        ==========================
        a PDF asks for a font map.
        the map is a pickle.
        the pickle is a command.
                        |
                        v
        a container sees a port the street cannot.
        the dev server reads past its own walls.
        a key walks you onto the host.
                        |
                        v
        root loads a model checkpoint.
        the checkpoint is another command.
                                             . . .
```

Bedside has retired on Hack The Box. Here is the route we verified, including the callback that failed and the bridge we used to keep testing.

<!-- seal:body -->

## 0x01 · the port you could see and the one you could not

Start with the assigned IP, not with a public walkthrough's IP. A TCP scan gives you two open doors and a third address on the map.

```bash
nmap -sT -Pn -p- --min-rate 2000 <assigned-box-ip>
```

```text
22/tcp    open      ssh
80/tcp    open      http
3000/tcp  filtered  ppp
```

`filtered` is a measurement, not a service name. Nmap's `ppp` label is only its guess for port 3000. The useful facts are that SSH and HTTP answer from Kali and 3000 does not. So inspect the web service first, and remember 3000 if you later land somewhere with a different network view.

<figure class="terminal-shot" style="--shot-ratio:1918 / 560">
  <a class="terminal-shot__link" href="/assets/bedside/recon.png" aria-label="Open the full-size Bedside scan screenshot">
    <span class="terminal-shot__frame">
      <img src="/assets/bedside/recon.png" alt="Kali Nmap output: SSH and HTTP open, TCP 3000 filtered" loading="lazy">
      <span class="terminal-shot__box" data-label="1" style="left:0.3%;top:49%;width:20%;height:23%" aria-hidden="true"></span>
    </span>
  </a>
  <figcaption><strong>1</strong> Two reachable services. Keep the filtered 3000 in mind; it becomes reachable from the container.</figcaption>
</figure>

The site redirects to `bedside.htb`, and the research portal answers at `research.bedside.htb`. The portal advertises `pdfminer.six` in its response headers. A deliberately invalid image upload makes its error report the full destination directory, `/var/www/research.bedside.htb/uploads`. That disclosure is more than scenery: the PDF exploit needs the exact path to a second file it will make the parser open.

## 0x02 · a font map that was really a job ticket

The library name gives you a precise question to research: what does this version of `pdfminer.six` do with a font map named inside a PDF? [CVE-2025-64512](https://github.com/pdfminer/pdfminer.six/security/advisories/GHSA-wf5f-4jwr-ppcp) answers it. A PDF's font `/Encoding` can name a character map. The vulnerable parser appends `.pickle.gz` to that name, opens the file and deserializes it with Python's `pickle`. A pickle can call code while it is being loaded. The document is supposed to describe text; it instead points to a command.

The upload directory is the bridge. Put the gzip pickle there first, then upload a PDF whose font points at that same absolute path. PDF name syntax encodes each slash as `#2F`:

```text
/Encoding /#2Fvar#2Fwww#2Fresearch.bedside.htb#2Fuploads#2Fbedside-bind
          └─────────────────────── path to bedside-bind.pickle.gz ─────────┘
```

The website accepts the archive and the PDF. A watcher inside a `datawrangler` container processes PDFs from `uploads` with the vulnerable parser every 30 seconds. Waiting for a shell was tempting, but silence would not tell us whether the PDF failed to parse or the callback failed to travel. We made the first payload write a uniquely named text file into `/datastore/processed`. The trainer had counted 23 files there before the upload and 24 afterward. The watcher normally writes extracted PDF text to `/datastore/staging`, so the extra file in `processed` was the payload's work. That was proof of execution without relying on a network callback.

```text
before PDF payload:  /datastore/processed  ->  23 files
after PDF payload:   /datastore/processed  ->  24 files
new file:            bedside-storeproof-20261209.txt
```

The exact date in the marker is incidental. The distinction between `staging` and `processed` is not. Count the directory the payload writes, not the one the application normally writes, or you can mistake routine processing for your own code.

## 0x03 · the callback that never rang

Our Kali listeners were up, and the uploaded PDF and gzip matched the originals byte for byte when fetched back. Still, the reverse shell did not arrive. That did not undo the proof above. It narrowed the problem to the callback path or the shell process, rather than the PDF deserialization.

For this live run, we changed the pickle's command to fork a process listening only on the target's `127.0.0.1:9001`. The target showed that port listening. We then carried that loopback port through an SSH tunnel and connected to it from Kali. The result was an interactive shell as `datawrangler`, UID 988.

There is an honest dependency here. We used the developer SSH key published in a [retired Bedside walkthrough](https://0xdf.gitlab.io/2026/12/05/htb-bedside.html) to build that temporary tunnel while debugging. Later, from the container shell, we retrieved the same key through the box's own vulnerability and compared its hash. The intended foothold uses the PDF to get the container shell before discovering the key; our tunnel was a practical bridge after the reverse callback failed on this instance.

## 0x04 · the service behind the wall

Inside the container, `id` says `datawrangler`. The question from the scan returns: what is on 3000 from this network view? `curl http://127.0.0.1:3000/` answers. Its page identifies itself as built with `esm.sh/x`. The container shares the host's network stack, so its localhost can reach a service Kali's external scan could only mark filtered.

<figure class="terminal-shot" style="--shot-ratio:1918 / 370">
  <a class="terminal-shot__link" href="/assets/bedside/foothold.png" aria-label="Open the full-size container and internal service screenshot">
    <span class="terminal-shot__frame">
      <img src="/assets/bedside/foothold.png" alt="Container shell as datawrangler, esm.sh/x page on localhost 3000, encoded path returning host name bedside" loading="lazy">
      <span class="terminal-shot__box" data-label="1" style="left:0.3%;top:29%;width:46%;height:11%" aria-hidden="true"></span>
      <span class="terminal-shot__box" data-label="2" style="left:0.3%;top:53%;width:22%;height:10%" aria-hidden="true"></span>
      <span class="terminal-shot__box" data-label="3" style="left:0.3%;top:76%;width:10%;height:10%" aria-hidden="true"></span>
    </span>
  </a>
  <figcaption><strong>1</strong> Container identity. <strong>2</strong> The dev server fingerprint. <strong>3</strong> A file read that returns the host's name.</figcaption>
</figure>

That last line is the test, not a decoration. [CVE-2026-102657](https://github.com/advisories/GHSA-g3c2-rjq2-c763) lets an encoded `..` path escape the server's intended project directory. Use `--path-as-is` so `curl` does not clean up the path before sending it:

```bash
curl --path-as-is -s \
  http://127.0.0.1:3000/%2e%2e/%2e%2e/%2e%2e/%2e%2e/etc/hostname
# bedside
```

The output says `bedside`, the host's name, rather than `data-wrangler`, the container's. That is the boundary crossing. Once a harmless file proves the read, aim it at `/home/developer/.ssh/id_rsa`. The file is an Ed25519 private key despite its `id_rsa` name. We checked its hash against the key used for the debug tunnel, then used it to log in as `developer` and recover the user flag. Keep the key and flag out of screenshots and published notes.

Hack The Box's Guided Mode points at a second `esm.sh` file-read route. We also verified a request using the `raw=1&module=1` query parameters against `/etc/hostname`. It returned `bedside`. The two routes reach the same lesson: a development server with file access should not be reachable across a weaker boundary.

## 0x05 · the trainer that trusted the next file

As `developer`, ask `sudo` what you may run. It permits one exact command with no password:

```text
(ALL) NOPASSWD: /usr/bin/python3 /opt/trainer/bedside_trainer.py
```

Read that script before running it. It collects training samples from `/datastore/processed`, builds a model and then loads the newest `*.pt` checkpoint in `/datastore/checkpoints` with MONAI's `CheckpointLoader`. The `developer` account cannot write the datastore, but `datawrangler` can: the directory is shared between the container and host, with matching ownership. The less privileged container can choose the file the root-run trainer will trust.

That is [CVE-2025-58756](https://github.com/Project-MONAI/MONAI/security/advisories/GHSA-6vm5-6jv9-rjpj) in this box's clothing. A PyTorch checkpoint can contain pickle content. Loading a stranger-controlled checkpoint can run its rebuild instruction before anyone checks whether it was a useful model.

Our first trainer run did not reach that line. It tried to load a `.txt` file from `processed` as an image and crashed. The script's allowed-extension list includes `txt`, but its image loader cannot read one. The PDF watcher also kept recreating our proof marker there. We preserved the 24 text files under `/datastore/raw/bedside-processed-backup`, placed a valid 64×64 PNG in `processed` and briefly made that directory read only. Now the trainer could build a model from the PNG and reach the checkpoint.

```text
processed before:  24 text files  ->  LoadImage error, checkpoint never reached
processed for test: one RGB PNG   ->  model built, checkpoint loaded
```

The malicious checkpoint's rebuild instruction copied Bash to `/var/tmp/bedside-root` and set its setuid bit. Run the one allowed `sudo` command. The log reports that it found the checkpoint, then throws a `TypeError` because the payload returned an integer where a model state belonged. The error is after the code executed. Check the file instead of treating the stack trace as failure.

<figure class="terminal-shot" style="--shot-ratio:1918 / 640">
  <a class="terminal-shot__link" href="/assets/bedside/root-proof.png" aria-label="Open the full-size root verification screenshot">
    <span class="terminal-shot__frame">
      <img src="/assets/bedside/root-proof.png" alt="Developer sudo rule, root-owned setuid Bash copy, and id showing effective UID zero" loading="lazy">
      <span class="terminal-shot__box" data-label="1" style="left:3%;top:43%;width:49%;height:7%" aria-hidden="true"></span>
      <span class="terminal-shot__box" data-label="2" style="left:0.3%;top:61%;width:49%;height:7%" aria-hidden="true"></span>
      <span class="terminal-shot__box" data-label="3" style="left:0.3%;top:78%;width:68%;height:7%" aria-hidden="true"></span>
    </span>
  </a>
  <figcaption><strong>1</strong> The exact root-run script. <strong>2</strong> The root-owned setuid copy. <strong>3</strong> <code>euid=0</code> verifies host root.</figcaption>
</figure>

```bash
/var/tmp/bedside-root -p -c id
# uid=1000(developer) ... euid=0(root)
```

The `-p` matters because Bash otherwise drops the elevated effective UID. With host root verified, the root flag was readable. Hack The Box accepted both flags and every Guided Mode task.

## 0x06 · the honest caveat

There are three separate trust crossings here. The PDF parser let a document choose a pickle to load. The development server let a network request choose a host file to read. The trainer let a container-writable checkpoint choose code to run as root. None required a complicated exploit after the wrong file crossed the boundary.

The live run also had one shortcut worth leaving in ink. Our reverse callback never arrived, so the interactive container shell used a loopback bind and a tunnel built with a key from a public retired guide. We subsequently read that same key through the `esm.sh` file disclosure and verified the match. The PDF execution, internal service, file read, checkpoint load and root result were all tested on our instance. The shortcut was the transport into the container shell, not the evidence for the later steps.

After the test, we restored the `processed` directory's permissions and moved its text files back. The lab still holds the uploaded PDFs, checkpoint and setuid copy for inspection while the temporary instance lives.

## 0x07 · outro

```text
the PDF called a pickle a font map.
the dev server called the host's key a project file.
the trainer called a command a model checkpoint.

three names. three opened files. three instructions that ran.

read the file that reads the file. trust no model. wear black.

                                                            EOF
```

<!-- seal:end -->

---

*HTB: Bedside, a medium Linux box about a PDF that issued orders, a localhost service that read past its walls, and a checkpoint root should never have trusted.*
