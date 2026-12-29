---
title: "Programmeringsspråk for AI-agenter er ikke laget for deg"
date: 2026-12-29
draft: false
description: "Et programmeringsspråk for AI-agenter er laget for den som skriver koden. Claude bygde en app i et slikt språk, og en lokal modell lærte det av eksempler."
excerpt: "For et år siden lot jeg AI skrive en fraktaltegner og åpnet aldri koden. Denne gangen var det koden som overrasket: et språk laget for agenter. Så måtte en modell på min egen Mac lære det."
tldr: "Folk har begynt å lage programmeringsspråk som AI-agenter skal skrive i, og Claude bygde en ferdig Mac-app til meg i et av dem på under en time. En modell på min egen Mac gikk fra 0 til 8 av 9 programmer i språket da den fikk lese manualen og eksempelprogrammene. Ha begge deler på disken før du gjør deg avhengig av et slikt språk."
categories: ["AI", "Development"]
tags: ["Blood", "AI agents", "Claude Code", "Programming languages", "Local LLM", "Qwen"]
author: "Pedro Dias"
featuredImage: "/images/blog/2026-12-29-ai-agent-programming-language/featured.jpg"
featuredAlt: "En lilla fraktal av blanke kuler, tett pakket mellom ringer av stadig mindre kuler, tegnet av appen Fractal Flyer"
imageCredit: "© Pedro Dias"
---

For et år siden skrev jeg om [tre apper som AI bygde for meg](/nb/blog/2025-12-29-beyond-comfort/). En av dem var en fraktaltegner i DirectX og assembler. Jeg skrev også dette: «Jeg åpnet aldri koden.»

Denne uken ba jeg om fraktaler igjen. Claude skrev appen i et språk som heter Blood, og denne gangen åpnet jeg koden.

Det jeg fant der, handler om mer enn én app. Folk har begynt å lage programmeringsspråk for noen andre enn deg.

Så lot jeg en modell på min egen Mac prøve seg på det samme språket. Uten noe å lese svarte den først i Go.

## Programmeringsspråk for AI-agenter: forfatteren er en annen

Jeg tipper at de neste programmeringsspråkene lages for den som skriver koden, og stadig oftere er det ikke et menneske.

Alle språk du kan, er laget for et menneske ved et tastatur. Vi mennesker vil ha noe som er behagelig å skrive, og som ligner nok på det vi kan fra før til at det er verdt å bytte. Derfor lar språkene deg sløyfe ting. Kompilatoren gjetter, eller så må du huske det selv.

En agent trenger andre ting:

- At alt står der det brukes, fordi agenten kanskje bare leser den delen av koden.
- Et svar på sekunder, så den kan prøve, feile og prøve igjen.
- Feilmeldinger som sier hvordan feilen rettes, så den kan rette seg selv uten at du limer inn logger.
- En manual for akkurat den versjonen du har på maskinen, for det den husker, kan være feil.

Mer skriving koster en agent lite. Det er gjettingen som koster.

Da jeg sjekket 29. desember, hadde [agentlanguages.dev](https://agentlanguages.dev/) oversikt over 83 språk som er laget for at agenter skal skrive i dem. Noen tar det helt ut. [Edict](https://github.com/Sowiedu/Edict) sier dette på forsiden: «No parser. No syntax. Agents produce AST directly as JSON.» Det finnes ingen kode å skrive. Agenten gir kompilatoren strukturen i programmet som data.

Det er denne delen jeg blir helt satt ut av. Så lenge jeg har skrevet kode, har et språk vært noe mennesker lagde til mennesker.

## Fractal Flyer: en ferdig Mac-app i et språk i pre-alpha

Claude Opus 5.6 bygde en native Mac-app i Blood på under en time.

Blood er ett av de 83. Språkets [eget nettsted](https://blood-lang.org/) kaller det ikke et språk for AI, men har en ferdig prompt til agenten din. Skaperen, Kit Langton, [sier dette i et intervju](https://www.youtube.com/watch?v=QOGvNOcbE5U&t=1401s): «we don't read the code. We don't write the code, give or take». [Senere i intervjuet](https://www.youtube.com/watch?v=QOGvNOcbE5U&t=1913s) sier han at agentene skal skrive Blood, men at «the properties I want are for the human».

Dette var prompten for appen:

```text
Let's create our first project in blood. You're on MacOS, and I want you to create an amazing fractal flyer app, something that I can "fly" around in a fractal with, like Mandelbrot, Julia etc. Impress me, I want to be able to demo this app to my friends and colleagues so it needs to be smooth and look and feel polished. Go ahead!
```

Ingen spesifikasjon. Jeg fikk seks verdener å fly gjennom, tre av dem i 3D, og en omvisning i tillegg.

{{< img src="/images/blog/2026-12-29-ai-agent-programming-language/six-worlds.jpg" alt="Seks fraktaler i et rutenett: Mandelbrot, Mandelbulb, Julia, apollonske kuler, Burning Ship og Mandelbox" caption="Øverst: Mandelbrot, Mandelbulb, Julia. Nederst: Apollonian, Burning Ship, Mandelbox. Alle er tegnet av appen." credit="© Pedro Dias" >}}

Det ble rundt 3 900 linjer, om lag 540 av dem Metal-shadere, med 27 tester som alle er grønne. Jeg anslår det til om lag 14 dollar til listepris på API-et, uten de rundt 3 dollarene oppsettet kostet. Appen kjører på Macen min og har ikke gitt meg en eneste feil.

Koden ligger på GitHub: [digitaldias/fractal-flyer](https://github.com/digitaldias/fractal-flyer). For å kjøre den trenger du en Mac med Apple silicon, macOS 15 eller nyere, Blood 0.0.25 og `just`.

Helt knirkefritt gikk det ikke: etter en grov opptelling gjettet Claude sju steder på metodenavn som ikke fantes.

## Hvis AI forsvinner: hvem kan skrive denne koden da?

Kode i et språk som stort sett bare agenter kan skrive, er en gjeld du kanskje ikke klarer å betale tilbake selv.

Dagens tekniske gjeld er ille nok, men noen har en gang forstått koden, og du kan ansette folk som kan språket. Ta bort begge deler. Ingen skrev den, kanskje ingen leste den, og språket er så nytt at det knapt finnes noen å ansette. Er det flere størrelsesordener verre? Jeg har ikke sett noen måle det.

AI trenger ikke å forsvinne for at dette skal gjøre vondt. Prisen kan gå opp, tilgangen kan bli borte, eller modellen du lener deg på, kan bli pensjonert. Anthropic publiserer [pensjoneringsdatoer for modellene sine](https://platform.claude.com/docs/en/about-claude/model-deprecations), og kall til en pensjonert modell feiler.

Så test det før noe viktig er avhengig av det. Slå av agenten, gjør én liten endring for hånd, og ta tiden.

En modell du kjører selv, forsvinner ikke. Men kan den skrive det nye språket?

## Kan en lokal modell skrive Blood? Ja, når den har lest eksemplene

En modell på min egen Mac skrev Blood som virket, i åtte av ni forsøk da den hadde manualen og eksempelprogrammene. Uten noe å lese klarte den ingen.

Jeg lot Claude sette opp testen. Modellen var [Qwen4-35B-A3B](https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF), komprimert til 4 bit og kjørt med llama.cpp. Den fikk tre små oppgaver: en leser for konfigurasjonsfiler, en Mandelbrot-fraktal i ren tekst og et kontoregnskap. Hver oppgave fikk tre forsøk med inntil åtte svar, og etter hver bom fikk den kompilatorfeilen eller den feilede testen tilbake.

| Det modellen hadde | Programmer som besto |
| --- | --- |
| Python | 9 av 9, alle på første svar |
| Blood, ingenting å lese | 0 av 9 |
| Blood, manualen | 1 av 9 |
| Blood, manual og eksempelprogrammer | 8 av 9, etter 4 til 8 svar |

Uten noe å lese var alle de ni første svarene Go-programmer. Med manualen kom den nærmere, men den falt stadig tilbake på vaner fra andre språk. I 18 av 70 forsøk ble den avvist for `let mut`, Rust-syntaks som Blood har fjernet, selv om manualen sier at den ikke skal brukes. Med eksemplene skjedde det i 3 av 51.

Begrensningene: én modell med tenking slått av, tre små oppgaver, tre forsøk på hver. Den kunne ikke åpne filer eller kjøre kommandoer slik Claude kunne. Manualen var skill-filen og tre referansesider, ikke alle signaturene i standardbiblioteket. Eksemplene viser hvordan man leser en fil og håndterer feilene, noe alle tre oppgavene trenger, og flere av dem teller eller sorterer linjer, tett opp til to av oppgavene. Ingen eksempler tegner en Mandelbrot-fraktal, og den oppgaven gikk likevel fra én av tre til tre av tre.

Så for små programmer finnes det en reserveløsning, så lenge manualen og eksemplene ligger på disken din. Om den kunne ha vedlikeholdt Fractal Flyer, har jeg ikke testet.

## Programvare skrevet og vedlikeholdt av AI: koden blir engangsvare

Jeg tipper at koden blir den delen du kaster. Det du tar vare på, er det du ville ha, skrevet ned, og testene som beviser at du fikk det.

Det kommer en bedre modell, eller et bedre språk. Du porterer ikke den gamle koden for hånd. Du gir fra deg beskrivelsen og testene og ber om appen på nytt.

Da går testene fra å være et ork til å være det du eier. I testen med den lokale modellen kompilerte et program uten å klage og skrev likevel ut noe som var feil. Testene fanget det.

Risikoen blir ikke borte. Det trengs en modell for å skrive på nytt, så ha tester et menneske kan lese, og vit [hvilken modell du ville brukt](/nb/blog/2026-11-05-model-choice-is-a-bet/) hvis din forsvant.

## Hva et språk laget for AI endrer: kompilatoren svarer deg

En kompilator laget for agenter forteller den som skriver, hva som er galt, og hva som skal stå der i stedet.

Denne funksjonen sjekker om en fil finnes:

```text
namespace demo

fn has_config() -> bool {
    std.sys.Fs.exists("config.txt")
}

pub fn main() -> u8 {
    if has_config() { 0 } else { 1 }
}
```

Blood 0.0.25 godtar den ikke. Jeg har kuttet slutten av hver melding:

```text
[check] rejected service_wiring: this call needs `std.sys.Fs`, which the enclosing definition does not hold — write `needs { std.sys.Fs }` on it
```

Så du legger til det, og får nei igjen: `main` trenger samme linje, og kallet kan feile:

```text
[check] rejected unhandled_failure: `std.sys.Fs.exists` raises `std.sys.IoError`, which is not handled here — write `try ...`, or handle them with `catch`
```

Denne versjonen går gjennom:

```text
namespace demo

fn has_config() -> bool needs { std.sys.Fs } fails { std.sys.IoError } {
    std.sys.Fs.exists("config.txt")?
}

pub fn main() -> u8 needs { std.sys.Fs } fails { std.sys.IoError } {
    if has_config()? { 0 } else { 1 }
}
```

Nå sier første linje i hver funksjon hva den rører, og hvordan den kan feile.

## Lær Claude et nytt programmeringsspråk: to prompter

Claude kan lære et språk den knapt kjenner, hvis manualen ligger på disken din og en `CLAUDE.md`-fil peker på den.

Det som fikk Blood til å falle på plass for meg, er at manualen følger med. Dette er de to promptene jeg skrev i Claude Code 2.1.358 før jeg ba om noen app. Den første er linjen Bloods egen README foreslår:

```text
Set up Blood from https://github.com/anomalyco/blood and read its skill.
```

```text
create a CLAUDE.md file here with the necessary instructions for writing in blood. Make sure to also create a projects subfolder where we can test it out.
```

Den første prompten installerer programvare, så se på hva du får. Jeg har bare testet disse med Blood. For et annet språk bytter du navnet og adressen, og endrer «read its skill» til «read its docs».

Linjen jeg ville kopiert inn i enhver `CLAUDE.md`, sier at agentens kunnskap om språket ikke er til å stole på, og at dokumentasjonen som ble installert med kompilatoren, er fasiten.

Pek den mot eksempelprogrammene også, ikke bare manualen.

I fjor leste jeg altså ikke koden, for det slapp jeg. I år leste jeg den og fant et språk det ikke er meningen at jeg skal skrive.

Ville du levert noe i et språk ingen på teamet ditt kan skrive?

## FAQ

### Hva er et programmeringsspråk for AI-agenter?

Det er et språk laget med tanke på at en AI-modell skriver det meste av koden. Regn med eksplisitte signaturer, raske sjekker og feilmeldinger som sier hvordan feilen rettes.

### Kan en lokal LLM skrive et nytt programmeringsspråk?

I denne testen ja, med hjelp. Qwen4-35B-A3B klarte 8 av 9 små Blood-programmer med manualen og eksempelprogrammene for hånden, mot 1 av 9 med bare manualen.
