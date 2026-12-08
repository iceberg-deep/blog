---
layout: post
title: "The Model That Ate What You Fed It"
subtitle: "HTB SmartHire, where an AI hiring platform hides a model server behind a second name, the model server still wears the login it shipped with, and the model itself is a recipe of actions you get to rewrite"
date: 2026-07-17 12:00:00 +0000
description: "HTB SmartHire walkthrough. A medium Linux box: a hidden MLflow server with default creds, a model pickle you overwrite for RCE, blind egress, and a .pth line root runs."
image: /assets/og/smarthire.png
tags: [hackthebox, writeup]
---

SmartHire sells the dream of an AI that reads resumes so a human never has to, and the dream is a thin coat of paint over a machine-learning platform doing the real work behind it. The front-end tells on that platform in the words it uses, and a second name fuzzed out of the same IP leads you straight to it. The model server there never changed the login it shipped with, and the models it stores are not data at all. They are pickles, which means they are recipes of actions that get run the moment something loads them. The whole box is what happens when a platform trusts a stranger to feed it something inert and gets handed code instead. And when the machine will not phone home, you stop asking it to speak and make it leave notes in a room you already hold a key to.

```
        s m a r t h i r e        (medium · linux)
        =============================
        the front door sells you an AI.
        the back door runs the model.
        the back door kept its factory lock.
                        |
                        v
        the model is not a file you read.
        it is a recipe the box cooks on load,
        so you rewrite the recipe.
                        |
                        v
        the box will not call you back, so you
        have it leave the answer in its own store.
                                              . . .
```

SmartHire has retired. The full chain, from the second vhost to host root, follows below.

<!-- seal:body -->

## 0x01 · two doors and a model server

SmartHire answers on two ports and points you at a name.

```
PORT   STATE SERVICE VERSION
22/tcp open  ssh     OpenSSH 8.9p1 Ubuntu
80/tcp open  http    nginx 1.18.0 (Ubuntu)
```

Port 80 bounces you to `smarthire.htb`, a Flask site that calls itself SmartHIRE and sells the dream of an AI that reads resumes so a human never has to. You register, you land on a dashboard, and the app hands you a small ritual. You upload a CSV of hiring data, it trains a model for your company, and then `/predict` runs that model against whatever you ask. The front-end JavaScript talks in a very specific dialect while it does this. It names things `registered_model`, `version`, `creation_timestamp`. That is not generic web noise. That is the vocabulary of MLflow, and it means the site is a thin coat of paint over a machine-learning platform doing the real work behind it.

A site that leaks the name of its backend is a site telling you where to look next. So you fuzz for virtual hosts, the trick where one IP quietly serves several sites and only hands you the right one if you ask for it by name.

```
ffuf -H "Host: FUZZ.smarthire.htb" -u http://<target> -w <subdomain wordlist>
=> models.smarthire.htb   ->   401  WWW-Authenticate: Basic realm="mlflow"
```

There it is. The paint had a door behind it, and the door says mlflow right on the plate.

## 0x02 · the lock that shipped with the combination printed on it

`models.smarthire.htb` is the MLflow tracking server, version 2.14.1, the actual brain the front-end has been quietly using. It is guarded by MLflow's own basic auth, which sounds like a wall until you remember how that feature ships.

MLflow's built-in auth is born with one account already in it. A username and a password baked into the install, meant to be changed on first login and, as always, not changed. You try the factory pair and the server opens.

```
GET /api/2.0/mlflow/experiments/search    (Basic [ the factory-default mlflow login ])   =>   200
```

Think of a gym locker that comes from the store preset to 0-0-0-0, with a card taped to the front telling you to please pick your own numbers. Everyone means to. Half the row never does. You do not pick the lock on those lockers. You just try the combination the manufacturer printed and walk in. The default is not a weak password. It is a published one.

You are now talking to the tracking server as its administrator, which means you can list every experiment, every run, and every model it has ever stored.

## 0x03 · the model that ate what you fed it

Admin on the tracking server is not a shell. The shell comes from what these models are made of, and it is the oldest mistake in machine learning wearing a lab coat.

Every registered model here is stored as a Python pickle. Your company's model lives at a run artifact, and its descriptor spells out exactly how it gets loaded.

```
source: mlflow-artifacts:/0/[ the run id ]/artifacts/model
MLmodel  =>  flavor: python_function
             python_model: python_model.pkl        (cloudpickle)
             loader_module: mlflow.pyfunc.model
```

That last part is the whole box. A pickle is not a data file you read. It is a set of instructions for rebuilding a Python object, and rebuilding it means running the steps the file describes. When MLflow loads this model, it unpickles `python_model.pkl`, and unpickling is not reading. It is doing.

Picture a recipe card that, instead of listing ingredients, lists actions for the kitchen to perform. A normal card says two eggs, one cup flour. This card says whatever is written in the action boxes, and the cook does not read the boxes aloud, the cook carries them out. Hand the kitchen a card that says crack two eggs and it cooks. Hand it a card whose action box says unlock the back door and it unlocks the back door. The pickle is a recipe of actions, and load-time is the cook reading it with a knife already in hand.

So you do not need to break the model. You need to replace it. And MLflow, running with `--serve-artifacts`, exposes an artifact proxy API that lets you write straight into the store. You forge a pickle whose rebuild instruction is a single command execution, and you `PUT` it over the real one.

```
# the malicious pickle's rebuild step is [ a call that hands one shell command to the OS ]
PUT /api/2.0/mlflow-artifacts/artifacts/0/[ the run id ]/artifacts/model/python_model.pkl   =>   200
```

The exhibit has been swapped while the guard was away. Now you ring the bell on the front-end and ask it to fetch the model.

```
POST /predict     (as your registered app user)
# -> the main app calls mlflow.pyfunc.load_model -> downloads your pickle -> unpickles -> your command runs
```

And here is the first tell that it worked, delivered as an error the app could not help but blurt out. Your rebuild step runs a command, that command returns a plain integer to the operating system, and MLflow then tries to treat that integer as the loaded model. It reaches for a method the number does not have and falls over.

```
=> 'int' object has no attribute 'load_context'
```

That stack trace is a confession. The only way MLflow ends up holding an integer where a model should be is if your code ran first and handed it one. The crash is the receipt.

## 0x04 · the box that would not phone home

You have code execution and almost nothing to show for it, because the box will not talk back the way you want it to.

The obvious move fails first. A reverse shell asks the target to call you, and every one of those calls hangs until it times out, on every port you try. The box has had its outbound line cut. Its firewall drops egress, so it can hear you knock but it cannot dial out. Before you blame your own setup, this is the machine, not you. It simply will not phone home.

So how do you even confirm the command ran, when the only sign is a crash that could have a dozen causes? You stop asking it to speak and you time it instead. You send a model whose command is to hold still for six seconds, and you watch your own request.

```
# the pickle's command is [ sleep for 6 seconds ]
POST /predict   ->   request returns in ~16s instead of the usual ~10s
```

It is knocking on a soundproof door. You cannot hear anyone inside say yes, but if you knock and then count six full seconds before the latch turns, someone in there heard you and did exactly what you asked. The pause is the proof, and the extra six seconds are the pause.

Now the real problem. You can run commands but you cannot read their output, and the box will not send it to you. So you make it write the answer somewhere you are already allowed to look. The box already runs one service that holds files and hands them back on request. The MLflow artifact store, the very thing you just wrote your pickle into. So you have your command pipe its output into the artifact store through the box's own localhost, and then you read it back with the same artifact API you used to plant the pickle.

```
# via the RCE, push command output into the artifact store over localhost:
[ run: send the output of your command into an artifact PUT on 127.0.0.1 ]

# then read it back from your own machine, using the admin login from 0x02:
GET /api/2.0/mlflow-artifacts/artifacts/0/[ the run id ]/artifacts/[ your dropped file ]
```

The silence never mattered once you stopped asking the box to speak and started having it leave notes in a room you already had a key to. What comes back tells you who you are.

```
uid=1000(svcweb) gid=1000(svcweb) groups=1000(svcweb),1001(mlflowweb),1002(devs)
host smarthire   home /home/svcweb   cwd /var/www/smarthire.htb
```

You are `svcweb`, and worth noting for later, you are in the `devs` group.

## 0x05 · a key left in your own pocket

An in-band shell that speaks through timing and file drops is a miserable way to work. You want a real one, and the box left you the means.

Port 22 is open inbound. Egress is dead, but ingress is fine, and SSH does not need the box to call you. It just needs the box to trust a key you already hold. So through the same RCE you append your own public key to `svcweb`'s list of trusted keys, and then you knock on the front door like an invited guest.

```
# via the RCE, add your public key to svcweb's authorized_keys
[ run: append your ssh public key to /home/svcweb/.ssh/authorized_keys ]

ssh -i [ your key ] svcweb@<target>
cat ~/user.txt
████████████████████████████████
```

You wrote the lock and the key in the same motion. The box could not call out, but it never had to. You brought the phone line with you.

## 0x06 · the line that ran itself

You are a real user now. The way up is a chore someone left root permission to run.

```
sudo -l   =>   (root) NOPASSWD: /usr/bin/python3.10 /opt/tools/mlflow_ctl/mlflowctl.py *
```

You may run one specific admin script as root without a password, and the wildcard at the end lets you pass it any arguments. That script is owned by root and you cannot edit it, so the trick is not in the script's arguments. It is in what the script does the moment it starts. At the top of the file, before it does anything you asked, it walks a plugins folder and registers every directory inside it.

```python
for path in PLUGINS_DIR.iterdir():
    if path.is_dir():
        site.addsitedir(str(path))     # runs at import, for plugins/core and plugins/dev
```

`site.addsitedir` looks harmless. It is the Python function that tells the interpreter about a folder of libraries. But it carries a decades-old quirk that almost nobody remembers. When it scans a folder, it reads any `.pth` file it finds, and for most lines a `.pth` file is just a path to add. But any line that begins with the word `import` does not get added. It gets executed, on the spot, as Python code.

That is the whole lever. A `.pth` file is supposed to be a list of folders, a boring index card that says also look in here. But the format has a secret rule that any line starting with import is run instead of read. It is a to-do list where most items are locations, except any line you begin with the magic word gets done rather than filed. And you only need one folder in that list to be a folder you can write to.

You check, and `plugins/dev` is owned by `root:devs` and group-writable. You are in `devs`, from that groups line back in 0x04. So you drop a `.pth` file into it whose one line begins with import, and it holds an instruction to hand you a root-owned shell.

```
# write a .pth into the group-writable plugins/dev folder;
# its single line begins with `import` so python runs it as root at script start:
echo '[ import line that makes root drop a setuid copy of a shell ]' > /opt/tools/mlflow_ctl/plugins/dev/zz_pwn.pth

# now run the root script you are allowed to run; it registers the folder and runs your line:
sudo /usr/bin/python3.10 /opt/tools/mlflow_ctl/mlflowctl.py status
```

The script never meant to run your code. It just meant to load its plugins. But loading a plugin folder and running an attacker's line are the same motion once a `.pth` file is involved, and root did the running for you. Cash it.

```
[ run: the root-owned shell copy you just planted, asked for a root prompt ]
cat /root/root.txt
████████████████████████████████
```

Worth knowing so you do not chase a ghost. MLflow itself runs inside a Docker container on this host, but the Flask app, the sudo tooling, and this entire escalation live on the host itself. The root you just took is host root, not a container's.

## 0x07 · the honest caveat

SmartHire is four small acts of misplaced trust dressed up as an AI product, and not one of them is memory corruption.

The default login and the pickle are the same disease at two depths. Both are somebody trusting a thing to be inert that was never inert. A shipped-default credential is a lock whose combination is printed in the manual, and leaving it in place is not a weak choice, it is no choice at all. And a model artifact is not data. The whole point of pickle is that it rebuilds objects by running instructions, so any API that can overwrite a pickle can write code that the next load will run. An ML platform that trains your model server-side still deserializes that model on load. If a stranger can reach the store, the store is a shell.

The egress filter is the part worth sitting with, because it is a real defense and it still lost. Dropping outbound traffic genuinely kills the lazy reverse shell, and against a lazy attacker it wins. But data does not only leave through a shell. It leaves through any door the box already holds open, and this box held its own artifact store open by design, then let you both write to it and read from it. Silence on the phone line means nothing when the intruder can scribble in a room you have already agreed to let them into. Egress filtering buys time. It is not a wall.

And the last one, the `.pth` line that runs as root, is the quiet organizational failure that owns more real networks than any exploit. A convenience script left runnable as root, plus a plugin folder left writable by a group, plus a file format with a forty-year-old habit of running lines that start with import. None of those is a CVE. Each one alone is a shrug. Stacked, they are a crown. All it took was three separate people each deciding their own piece was fine.

## 0x08 · outro

```
the model server wore the front-end as a mask, and named itself out loud.
the lock still held the combination it shipped with.
the model was a recipe of actions, so you rewrote the recipe.
the box cut its own phone line, so you made it leave notes in a room you held a key to.
a plugin folder read a line that began with import, and root ran it.

silence on the wire is not silence on disk. cut the egress, they write to the store.

never ship the default. never unpickle a stranger. never run the label. wear black.

                                                            EOF
```

<!-- seal:end -->

---

*HTB: SmartHire, a medium Linux box about shipped defaults, why a model artifact is executable code, and the difference between silence on the wire and silence on disk.*
