# Script style rules (every episode)

## The main format: "the fix that keeps failing" (from @nurise_official's mailbox and car videos)

```
You just want [simple, relatable thing].
But your bitch-ass [neighbor / roommate] TODD keeps [absurd violation].
So you [real-world fix].            -> "Genius!" / "Perfect!" / "Clever!"
But Todd [beats it, with a "fucking" on the action].
So you [upgrade: the next REAL feature that exists for this reason].   -> "Much better!"
Except Todd [escalates harder: dumber, bigger, more unhinged].
... (5-6 rounds, each upgrade a real invention) ...
Now you can finally [simple thing].
[Twist: Todd wins anyway. The fix works, and it's still Todd.]
```

What makes it work:
- **The hook is the first sentence:** a relatable want, plus a named villain with an insult, in the first 3 seconds.
- **Every fix is real** (why mailboxes have flags and slots, why car handles hide, laminated glass, face unlock). It's secretly educational, so people watch to see the next fix, and it's satisfying.
- **The villain never gets tired.** Each counter is dumber and bigger: arm in the slot, rubber mask of your face, a sledgehammer.
- **Sarcastic one-word cheers** after each fix ("Genius!", "Perfect!", "Much better!", "Live in HD!") set up the next failure.
- **The f-word goes on the villain's action:** "reads your fucking mail", "breaks your whole fucking door", "a fucking sledgehammer".
- **The final twist:** you get the thing, and the villain still gets the last word ("It's from fucking Dale").
- **Our villain is TODD** (we don't copy Dale). The pigeon cameos.
- **Insults** attack the character, never an identity: bitch-ass, dumbass, goblin, menace. Never sexuality, race or similar, which is also the stuff that gets videos restricted.

## THE REFERENCE EPISODE: ep008 "Todd" (the bathroom). The user's favourite; match it every time

What it had, and what every new episode needs:
- **Hook in line 1:** relatable want + "your bitch-ass roommate Todd" + the violation, over an image that's already chaos.
- **Really random escalation:** every counter is dumber and bigger than the last (butter knife → takes the whole
  door → FaceTimes you with his MOM → climbs in the window → narrates like a nature doc → the vent).
- **Real fixes, sarcastic cheers:** lock / deadbolt / inside hinges / door sweep / frosted glass + bars / foam.
- **Swearing on Todd's moves:** "a fucking butter knife", "the whole fucking door", "a fucking nature documentary".
- **Todd never tries hard.** He's always eating cereal, bowl perfectly level, half-asleep eyes. Unbothered.
- **Series button: "It's fucking Todd."** Every Todd episode ends with you finally getting peace, then Todd
  appearing somewhere impossible. Keep this as the recurring catchphrase.
- **Recurring universe:** Todd's mom (from the FaceTime), the pigeon, the cereal bowl.

## General rules

1. **Hook in frame 1:** an impossible, insane image that's already happening (no setup), with Dan narrating it calmly like it's normal. The viewer has to think "wtf, how did we get here?" Then rewind.
2. **Swearing:** a "fucking" in most lines, placed on the word that lands the joke ("one fucking sock", "a fucking password"). It's rhythm, not filler.
3. **Every line is a left turn.** Nothing follows logically; each line escalates sideways into something nobody predicted.
4. **Dark but cartoon-dark:** death, divorce, prison, getting eaten, but stupid and silly, never mean.
5. **Deadpan delivery:** the more horrible it gets, the calmer Dan sounds.
6. **One quotable line per episode** that repeats or that people will comment ("Huss!", "Unexpected item in the bagging area").
7. **Callbacks and a loop:** the ending lands back on the hook image with one extra twist that makes it worse.
8. **A recurring universe:** the pigeon shows up somewhere. Recurring characters make people binge.
9. **Length and pace (standing rule, Dec 2026):** **30–40 s total**, about 9–10 short lines and **80–95 words**. Straight to the point, no dead air, but not rushed: Dan at normal speed (no `--tempo`), rendered with `--polish --fast` (pauses inside a line capped at 0.2 s, 0.15 s between lines) so each joke gets a beat to land. Hit the length by cutting words, never by speeding Dan up. ep009 (33.6 s at `--tempo 1.1`, 0.12/0.06 s pauses) was too fast; 55 s (ep008) drags. No line over about 4 s; cut any line that only sets up the next one. Every line has a strong visual.

10. **SIGNATURE: "certified dumbass" (standing rule, Dec 2026, from ep013).** Every episode, Dan calls the character
    doing the dumb thing a "certified dumbass" (usually "And you, being a certified dumbass, ..."). Always the same two beats:
    - **Snap zoom:** the camera slams (3 frames) from a medium shot into an extreme close-up of the character's stupid face
      (`kit.dumb_face` + `kit.dumbass_zoom`: crossed eyes, tongue out, one brow up) on the word "dumbass".
    - **The sting:** the same sound every time, `DUMBASS_STING` (the Taco Bell bong), on the start of "dumbass".
    **No pause after it** (user, Dec 2026): the next line follows at the normal 0.15 s gap, so don't set `PAUSE_AFTER`.
    Ending the take at "dumbass," as its own line is still fine: it gives the zoom its own shot.
    Never swap in the R-word or anything aimed at a real group: ad restrictions, and it punches at people instead of the character.

**Platform note:** on TikTok, swearing is fine. On YouTube Shorts, heavy profanity, especially in the first ~7 seconds, can get ads limited. If YouTube ad money matters for an episode, keep the first line clean and swear from line 2 onward.

## Sound effects: myinstants.com (standing rule)

All sound effects come from **myinstants.com**, not ElevenLabs. In an episode's `SFX` / `WORD_SFX`, write the
sound as `"mi:/media/sounds/<clip>.mp3"` (pinned, reproducible). `python3 myinstants.py search "door creak"`
lists clips and their paths. The pipeline downloads each clip once (cache: `runs/_sounds/myinstants/`), trims
leading silence, cuts it to the given length, normalises loudness and mixes it in on the word.

- Prefer meme-famous clips when they fit the joke (metal pipe falling, awkward crickets, record scratch, vine boom).
- **Copyright note:** myinstants is user-uploaded with no licensing. Clips ripped from films, TV, games or songs
  can get a video muted or claimed. Generic noises (doors, clicks, clangs) are low risk. Don't use clips of
  real people's voices as narration.
