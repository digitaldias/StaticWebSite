---
title: "Programming languages for AI agents aren't made for you"
date: 2026-12-29
draft: false
description: "A programming language for AI agents is built for whoever writes the code. Claude built an app in one, and a local model learned it from examples."
excerpt: "A year ago I let AI write a fractal renderer and never opened the code. This time the code was the surprise: a language shaped around agents. Then a model on my own Mac had to learn it."
tldr: "Programming languages are starting to be designed for AI agents to write, and Claude built me a finished Mac app in one of them in under an hour. A model running on my own Mac went from 0 to 8 of 9 programs in that language once it could read the manual and the example programs. Keep both on disk before you depend on such a language."
categories: ["AI", "Development"]
tags: ["Blood", "AI agents", "Claude Code", "Programming languages", "Local LLM", "Qwen"]
author: "Pedro Dias"
featuredImage: "/images/blog/2026-12-29-ai-agent-programming-language/featured.jpg"
featuredAlt: "A purple fractal of glossy spheres packed between rings of ever smaller spheres, rendered by the Fractal Flyer app"
imageCredit: "© Pedro Dias"
---

A year ago I wrote about [three apps that AI built for me](/blog/2025-12-29-beyond-comfort/). One of them was a fractal renderer in DirectX and assembler. I also wrote this: "I never opened the code."

This week I asked for fractals again. Claude wrote the app in a language called Blood, and this time I did open the code.

What I found there is bigger than one app. Programming languages are starting to be built for someone other than you.

Then a model running on my own Mac tried the same language. With nothing to read, its first answers were in Go.

## Programming languages for AI agents: the author has changed

My bet is that the next programming languages will be designed for whoever writes the code, and more and more that isn't a person.

Every language you know was shaped around a person at a keyboard. That person wants something pleasant to type, and close enough to what they already know that switching is worth it. So languages let you leave things out. The compiler guesses, or you keep it in your head.

An agent needs other things:

- Everything written where it's used, because the agent may only read that part of the code.
- A verdict in seconds, so it can try, fail, and try again.
- Errors that name the fix, so it can correct itself without you pasting logs.
- A manual for the exact version on your machine, because what it remembers can be wrong.

More typing costs an agent little. Guessing is what costs it.

[agentlanguages.dev](https://agentlanguages.dev/) tracked 83 languages designed for agents to write when I checked on 29 December. Some go all the way. [Edict](https://github.com/Sowiedu/Edict) says on its front page: "No parser. No syntax. Agents produce AST directly as JSON." There's no code to type. The agent hands the compiler the structure of the program as data.

This is the part that blows my mind. For as long as I've written code, a language was something people made for people.

## Fractal Flyer: a finished Mac app in a pre-alpha language

Claude Opus 5.6 built a native Mac app in Blood in under an hour.

Blood is on that list of 83. Its [own site](https://blood-lang.org/) doesn't call it a language for AI, though it has a setup prompt for your agent. Its creator, Kit Langton, [says in an interview](https://www.youtube.com/watch?v=QOGvNOcbE5U&t=1401s): "we don't read the code. We don't write the code, give or take". [Later in it](https://www.youtube.com/watch?v=QOGvNOcbE5U&t=1913s) he says agents will write Blood, but that "the properties I want are for the human".

This was the prompt for the app:

```text
Let's create our first project in blood. You're on MacOS, and I want you to create an amazing fractal flyer app, something that I can "fly" around in a fractal with, like Mandelbrot, Julia etc. Impress me, I want to be able to demo this app to my friends and colleagues so it needs to be smooth and look and feel polished. Go ahead!
```

No spec. I got six worlds to fly through, three of them in 3D, with a guided tour on top.

{{< img src="/images/blog/2026-12-29-ai-agent-programming-language/six-worlds.jpg" alt="Six fractals in a grid: Mandelbrot, Mandelbulb, Julia, Apollonian spheres, Burning Ship and Mandelbox" caption="Top: Mandelbrot, Mandelbulb, Julia. Bottom: Apollonian, Burning Ship, Mandelbox. All rendered by the app." credit="© Pedro Dias" >}}

It came to about 3,900 lines, some 540 of them Metal shaders, with 27 passing tests. My estimate is around $14 at API list price, not counting about $3 for the setup. It runs on my Mac and hasn't thrown an error at me.

The code is on GitHub: [digitaldias/fractal-flyer](https://github.com/digitaldias/fractal-flyer). To run it you need a Mac with Apple silicon, macOS 15 or later, Blood 0.0.25 and `just`.

It wasn't frictionless: by a rough count, Claude guessed method names that didn't exist in seven places.

## If AI goes away: who can still write this code?

Code in a language that mainly agents can write is a debt you may not be able to pay back yourself.

Today's technical debt is bad, but someone once understood the code, and you can hire people who know the language. Take both away. Nobody wrote it, maybe nobody read it, and the language is so new that there's hardly anyone to hire. Is that orders of magnitude worse? I haven't seen anyone measure it.

AI doesn't have to vanish for this to hurt. The price can go up, your access can stop, or the model you rely on can be retired. Anthropic publishes [retirement dates for its models](https://platform.claude.com/docs/en/about-claude/model-deprecations), and requests to a retired model fail.

So test it before anything that matters depends on it. Turn the agent off, make one small change by hand, and time it.

A model you run yourself stays. But can it write the new language?

## Can a local model write Blood? Yes, once it read the examples

A model on my own Mac wrote working Blood in eight of nine tries once it had the manual and the example programs. With nothing to read, it managed none.

I had Claude set up the test. The model was [Qwen4-35B-A3B](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF), compressed to 4 bits and run with llama.cpp. It got three small tasks: a config file reader, a text-mode Mandelbrot, and a bank ledger. Each got three tries of up to eight answers, with the compiler error or the failed test sent back after each miss.

| What the model had | Programs that passed |
| --- | --- |
| Python | 9 of 9, all on the first answer |
| Blood, nothing to read | 0 of 9 |
| Blood, the manual | 1 of 9 |
| Blood, manual and example programs | 8 of 9, after 4 to 8 answers |

With nothing to read, all nine first answers were Go programs. With the manual it got closer, but kept slipping into other languages' habits. In 18 of 70 attempts it was refused for `let mut`, Rust syntax that Blood has removed, although the manual says not to. With the examples, that happened in 3 of 51.

The limits: one model with thinking switched off, three small tasks, three tries each. It couldn't open files or run commands the way Claude could. The manual was the skill file and three reference pages, not the full library signatures. The examples show how to read a file and handle its errors, which all three tasks need, and several count or sort lines, close to two of them. No example draws a Mandelbrot, and that one still went from one of three to three of three.

So for small programs there's a fallback, as long as the manual and the examples are on your disk. Whether it could look after Fractal Flyer, I haven't tested.

## Software written and maintained by AI: the code becomes disposable

My bet is that the code becomes the part you throw away. What you keep is what you wanted, written down, and the tests that prove you got it.

A better model arrives, or a better language. You don't port the old code by hand. You hand over the description and the tests, and ask for the app again.

That turns tests from a chore into the thing you own. In the local model test, a program built without complaint and still printed the wrong thing. The tests caught it.

It doesn't remove the risk. Rewriting takes a model, so keep tests a person can read, and know [which model you'd use](/blog/2026-11-05-model-choice-is-a-bet/) if yours disappeared.

## What an AI-first language changes: the compiler talks back

A compiler built for agents tells the writer what's wrong and what to type instead.

This function checks whether a file exists:

```text
namespace demo

fn has_config() -> bool {
    std.sys.Fs.exists("config.txt")
}

pub fn main() -> u8 {
    if has_config() { 0 } else { 1 }
}
```

Blood 0.0.25 refuses it. I've cut the end of each message:

```text
[check] rejected service_wiring: this call needs `std.sys.Fs`, which the enclosing definition does not hold — write `needs { std.sys.Fs }` on it
```

So you add that, and it refuses again: `main` needs the same line, and the call can fail:

```text
[check] rejected unhandled_failure: `std.sys.Fs.exists` raises `std.sys.IoError`, which is not handled here — write `try ...`, or handle them with `catch`
```

This version passes:

```text
namespace demo

fn has_config() -> bool needs { std.sys.Fs } fails { std.sys.IoError } {
    std.sys.Fs.exists("config.txt")?
}

pub fn main() -> u8 needs { std.sys.Fs } fails { std.sys.IoError } {
    if has_config()? { 0 } else { 1 }
}
```

Now the first line of each function says what it touches and how it can fail.

## Teaching Claude a new programming language: two prompts

Claude can learn a language it barely knows if the manual is on your disk and a `CLAUDE.md` file points at it.

What made Blood click for me is that the manual ships with it. These are the two prompts I typed in Claude Code 2.1.358 before I asked for any app. The first is the line Blood's own README suggests:

```text
Set up Blood from https://github.com/anomalyco/blood and read its skill.
```

```text
create a CLAUDE.md file here with the necessary instructions for writing in blood. Make sure to also create a projects subfolder where we can test it out.
```

The first prompt installs software, so look at what you're getting. I've only tested these with Blood. For another language, swap the name and the address, and change "read its skill" to "read its docs".

The line I'd copy into any `CLAUDE.md` says that the agent's knowledge of the language is unreliable, and that the docs installed with the compiler are the truth.

Point it at the example programs too, not only the manual.

So last year I didn't read the code because I didn't have to. This year I read it, and found a language I'm not expected to write.

Would you ship something in a language nobody on your team can write?

## FAQ

### What is a programming language for AI agents?

It's a language designed on the assumption that an AI model writes most of the code. Expect explicit signatures, fast checks, and errors that say how to fix the problem.

### Can a local LLM write a new programming language?

In this test, yes, with help. Qwen4-35B-A3B passed 8 of 9 small Blood programs with the manual and example programs on hand, against 1 of 9 with the manual alone.
