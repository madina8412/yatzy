# Assignment 2: *group 10*

<!--
The group's report: 1–2 pages, in your own words. Keep the headings, and replace each comment with your text.
Write as you go: notes from each phase are much easier to turn into a report than memory. PLAYBOOK.md says what
each phase asks you to note down.
-->

| Member | Part |
|---|---|
| Madina | *scoring, game or app* |
| Safa | |
| Ansa | |

## What we found

<!--
Phase 1. The code as you got it: the four layers (scoring, dice, state, user interface) and where in the code each
one is, the smells you found (by name, with the line), what makes the code hard to test, the bugs I found by playing and by reading.

## The four layers in app.py
• Scoring: cats (lines 13–28), calc() (lines 177–236) and bonus calculations. Contains the scoring categories and rules.
• Dice: action_roll() (lines 149–164). Rolls the dice using random.randint(1, 6).
• Game state: __init__() (lines 98–103). Stores the dice, held dice, remaining rolls, scorecard, turn and message.
• User interface: compose() (lines 107–117), on_mount() (lines 119–134), show() (lines 286–342) and the Textual bindings. Displays the game
and handles user interaction.

## The bugs we found by playing and by reading:
•    One pair: Två lika. Högsta paret ska räknas. Koden väljer lägsta paret om det finns flera.
•    Two pairs: Två olika par. Koden kan felaktigt räkna fyra lika som två par.
•    Full House: Tre lika + två andra lika. Koden godkänner felaktigt även fem lika.
•    Bonus: Minst 63 poäng i övre delen ger 50 bonuspoäng. Koden kräver mer än 63. 
•    Maximize window: När fönstret maximeras syns bara poängtabellen enligt min observation.

## What we found

## Smells i `app.py`

1. **Mysterious Name** (`__init__` rad 98–103, `calc` rad 177, `action_score` rad 238, `show` rad 286)
   Variabler som `d`, `h`, `r`, `sc`, `c` och `u` går inte att förstå utan att läsa hela koden. `p` används till två olika saker: en lista med par i `calc` (Two pairs) och poäng i `action_score` och `show`.

2. **Long Method** (`action_score` rad 238–281, `show` rad 286–342)
   De gör för många saker på en gång. `show` ritar tärningar, fyller tabellen och skriver texter. `action_score` kollar rad, räknar poäng, startar ny runda och avslutar spelet. Båda har `# noqa: C901` (rad 238 och 286), så varningen om komplexitet har bara tystats.

3. **Switch Statements** (`calc`, rad 177–236)
   En lång if/elif med en gren per kategori. Kommer det en ny kategori får man klistra in en gren till.

4. **Duplicated Code** (`action_score` rad 279–280, `show` rad 325–327, `old_bonus` rad 344–348)
   Bonusen räknas ut på tre ställen. De är dessutom oense: `old_bonus` använder `>= 63` och de andra `> 63`. Även `[0, 0, 0, 0, 0]` och `[False, ...]` står på rad 100–101, 137–138 och 268–269.

5. **Magic Number** (`15` rad 154, 271 och 331, `3` rad 168, 251 och 318, `63` rad 279, 324, 325 och 348, `50` rad 235, 280, 327 och 348, `17` rad 245)
   Siffrorna står direkt i koden utan förklaring, och flera av dem på flera ställen.

6. **Dead Code** (`old_bonus`, rad 344–348)
   Metoden används ingenstans.

7. **Fragile mapping** (`action_score`, rad 245 och 250)
   `row - 2` och `row == 17` funkar bara så länge tabellen ser exakt ut som nu. Lägger man till en rad går det sönder.

## Varför koden är svår att testa

- `calc` (rad 177) ligger inne i `YatzyApp`, så man måste starta hela appen för att testa en poängregel, fast `calc` inte använder något från appen.
- `show` och `action_score` blandar spelregler med gränssnitt. Det går inte att testa att spelet tar slut utan att gränssnittet startar.
- `action_roll` använder `random.randint` direkt (rad 158), så man kan inte bestämma vilka tärningar som kommer upp i ett test.
- Spelets tillstånd (`self.d`, `self.sc` med flera, rad 98–103) sitter i appen, så man kan inte skapa ett spel i ett visst läge utan den.
- Bonusen finns på tre ställen, så ett test på ett av dem säger inget om de andra.
## How we worked

<!--
Phases 2–4, in short: the characterisation tests, how you split the code into three parts and what the boundaries
between them are (the names of the functions and the data they pass), and what each of you did with your part.
Refer to commits where it helps. Say which bugs you fixed, and how the test came first.
-->

## The numbers before and after

<!--
Phase 6. The measurements at the tags before and after (and extra, if you did phase 7), in a table: cyclomatic and
cognitive complexity (the average, and the worst function), maintainability index, lines of code, number of
functions, number of tests and coverage. Say how to repeat them: the tags and the command. Then say what the numbers
show, and what they do not.
-->

| Measure | `before` | `after` |
|---|---|---|
| | | |

## The new feature

<!-- Phase 5. What it does, why you chose it, and how TDD went: the first test, and what the tests drove. -->

## Extra improvement (optional)

<!--
Phase 7, if you did it. What you changed to improve the metrics further, the numbers at the tag extra, and whether
the code got better or only the numbers did. Delete this section if you did not do phase 7.
-->

## What we take with us

<!-- What you learned as a group: what worked, what you would do differently, and what surprised you. -->
