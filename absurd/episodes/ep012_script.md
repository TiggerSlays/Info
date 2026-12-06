# Episode 012: "Todd" (the shower)

**Post title:** He hasn't showered since 2019 🚿
**Format:** the fix that keeps failing, made to match ep008 (see STYLE.md, "The reference episode").
**Voice:** Dan, `eleven_v4`, one take per line, normal speed, then `--polish --fast` (0.2 s pauses inside a line, 0.15 s between lines).
**Sounds:** myinstants (pin the clips at build time).
**Length:** 9 lines, 88 words, aiming for 32–36 s.

## The hook (frame 1)

A grimy bathroom. You stand outside the shower curtain in a hazmat suit, holding a clipboard and a stopwatch, staring at the curtain like a prison guard. Green stink lines leak out from behind it. Dan, calm:
> "You're trying to watch your brother take a shower."

The weird-sounding line lands first; line 2 flips it straight away into the real reason, which is the smell.

## Script

| # | Line (Dan) | What we see | Sound (myinstants search) |
|---|---|---|---|
| 1 | You're trying to watch your brother take a shower. | **HOOK:** you in a hazmat suit with a clipboard, glaring at the shower curtain. Green stink lines curl out. | Shower running, then a suspicious silence |
| 2 | Todd hasn't showered since 2019. His smell killed the neighbor's fucking dog. | Todd in the doorway in a crusty tank top, flies orbiting his head, cereal bowl held level. Cut: the neighbor's dog keels over at the fence, legs up. | Flies buzzing, sad violin on "dog" |
| 3 | Mom says watch him, or she's having him put down. | Mom (from ep008, ep009, ep011) at the kitchen table, dead serious, sliding a vet's business card across. | Gavel / dramatic "dun dun dun" |
| 4 | Todd gets in fully dressed. With an umbrella. | Curtain pulls back: Todd standing under the water in jeans and a hoodie, holding an open umbrella. Bone dry. Deadpan eye contact. | Rain on umbrella, vine boom on "umbrella" |
| 5 | So you take the umbrella. He brought a raincoat. | You yank the umbrella away; Todd is already in a yellow raincoat and hood. | Record scratch, "bruh" |
| 6 | So you take the raincoat. He's wearing a fucking wetsuit. | Raincoat off: full black scuba wetsuit, mask, snorkel. He gives a thumbs up through the water. | Snorkel bubbles, "oh hell no" |
| 7 | So you blast him with a fucking pressure washer. | You in the hazmat suit, both hands on an industrial pressure washer, blasting Todd against the tiles. Steam everywhere. | Pressure washer / jet engine |
| 8 | Four years of crust falls off like a fucking shell. | Slow motion: a Todd-shaped crust shell cracks and slides off in two halves, thudding to the floor. | Egg crack, heavy thud |
| 9 | Inside is tiny Todd. He's been driving this whole time. | Inside the shell: tiny Todd (from ep011) sitting in a little seat with a steering wheel and levers, cereal bowl level. He waves. Freeze frame. | Record scratch on "Todd", car horn |

## Why it works

- **Hook:** a line that sounds wrong out of context, over an image that's already happening, flipped by line 2 into gross-out comedy. Nothing creepy, just a hazmat suit and a dying dog.
- **Dark humour:** a dog killed by a smell, and Mom threatening to have her own son put down, said flatly.
- **The fix that keeps failing:** umbrella → raincoat → wetsuit, each layer peeled away, then the pressure washer works too well.
- **Swearing on the beats:** "the neighbor's fucking dog", "a fucking wetsuit", "a fucking pressure washer", "like a fucking shell".
- **Callbacks:** Mom, the cereal bowl held level, and tiny Todd from ep011, who turns out to have been piloting Todd all along (the Todd button with a twist).

## Build notes

- **New:** grimy shower stall with a curtain on rings (reuse `bathroom_set`), hazmat suit for you, clipboard and stopwatch, stink lines (green emissive curves), flies (small spheres orbiting), umbrella, yellow raincoat, wetsuit with mask and snorkel (Todd re-coloured black), pressure washer with a spray stream (`stream()` from ep009), steam particles, a crust shell (a scaled-up Todd silhouette in brown that splits in two), a tiny cockpit seat with a steering wheel and levers.
- **Reuses:** Todd rig and cereal bowl, `ToddMom` from ep011, the mini Todd at scale 0.4, `backyard_set` fence for the dog shot, `splat()` for the crust pieces.
- **Sync:** sad violin on "dog", gavel on "down", vine boom on "umbrella", record scratch on "raincoat", bubbles on "wetsuit", pressure washer on "washer", crack and thud on "shell", record scratch on the last "Todd".
- **Voicing:** about 470 characters, so about 470 credits for one take of each line.
