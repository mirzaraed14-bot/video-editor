# YouTube page reads, 18 Dec 2026 (~17:30-17:50 PKT)

How these were read: a muted Claude-in-Chrome tab on `youtube.com/robots.txt` (no player), then `fetch()` of the watch, search and
channel pages, parsing `ytInitialPlayerResponse` (title, viewCount, lengthSeconds, shortDescription) and the chapter list. Nothing
was played or downloaded, and the tab was closed afterwards. The values below are copied from the tool output. Views are the live page count at the time of
reading; Velio's counts in `../velio/` are older snapshots.

## Watch pages (live views | length | title)

| id | live views | length s | title |
|---|---|---|---|
| -fgNFJCQZGk | 1,749,697 | 744 | How to Make Viral Stickman Animated Shorts Using FREE AI TOOLS (NO CLAUDE CODE) |
| M_1IGXSQX_g | 708,766 | 693 | Make Viral Stickman Shorts using FREE TOOLS (NO CLAUDE CODE) like Ricks Clips |
| Fiwp4CQm2uk | 126,153 | 440 | Why Your Stickman Animation Videos Get NO Views! (Fix This) |
| kB-TIOZEI9I | 608,973 | 1227 | CoryxKenshin Was Right About YouTube |
| Hs-dNVwDoGQ | 405,548 | 513 | Jacksepticeye Was Right About Youtube |
| QBEvxi5QIww | 1,638,228 | 1896 | PewDiePie Was Right About MrBeast |
| ItIw3BdKTT8 | 198,295 | 4359 | MrBeast Lead Editor Reveals The Hack Behind Billions of Views |
| fEeZhVkvywI | 499,154 | 767 | How to Escape EVERY YouTube Shorts View Jail |
| W7L2rZVyYmY | 119,823 | (not read) | Exposing The New YouTube Automation Goldrush (October 2026) |
| RFahjn6vfYY | **ERROR, "Video unavailable"** | - | (Sthenics Films, "Zack D Films vs Original": Velio lists 11,535,483) |

## Chapters and description openings (verbatim, cut)

- **-fgNFJCQZGk** chapters: 0s AI animation opportunity; 123s AI prompt and story setup; 237s Generating the first clip; 364s
  Continuing the story; 418s Finalizing animated clips; 468s Adding narration; 522s Editing and final output; 602s Thumbnails and
  publishing. Description opens: "Want to create entertaining 2D stickman animation videos with 3D-style backgrounds, just like the
  videos from Rick's Clips?"
- **M_1IGXSQX_g** chapters: 0s Rick's Clips vs my Short; 36s Why true stories get 4× the views; 88s The free master prompt in
  ChatGPT; 146s Picking one of 10 true story ideas; 190s How ChatGPT writes the story; 229s Matching Rick's style with screenshots;
  301s The reference image in Google Flow; 344s Generating the shots on free credits; 459s Free voiceover in Google AI Studio; 509s
  Editing in CapCut; 546s Fixing a shot that went wrong; 613s Zooms, transitions and a free export; 642s Recap and how to get the
  prompt; 667s The finished Short.
- **Fiwp4CQm2uk** chapters: 0s Why Your Stickman Animation Videos Aren't Getting Views; 42s Finding Better Stickman Animation Niches;
  68s Analyzing Successful Channels With ChatGPT; 100s Researching and Validating Video Ideas; 129s Choosing a Niche and Building Your
  Channel; 150s Writing Better AI Animation Scripts; 203s Exploring Different Language Markets; 260s Creating Visuals With AI; 309s
  Designing Your Main Character; 331s Generating Images With Google Flow Agent; ... Description: "why copying successful animation
  channels isn't enough — and how to find better niches ... a niche-flipping strategy using ChatGPT, study successful channels like Axen".
- **kB-TIOZEI9I** chapters: 0s The core issue; 79s The age restriction incident; 136s Comparison and appeal; 251s The policy team's
  response; 342s Questioning platform bias; 463s Escalation and platform action; 579s Pattern of mistreatment; 733s The burden of
  proof; 842s Community and peer reaction; 958s Broader implications. Description: "CoryxKenshin warned about where YouTube was
  heading, and now it's hard to say he was wrong."
- **Hs-dNVwDoGQ** chapters: 0s Shift in platform culture; 58s Bots and moderation issues; 96s Creator uncertainty; 137s Communication
  gaps; 207s The rise of AI content; 243s Automated system failures; 335s Escalating platform hurdles; 417s The impact of automation;
  451s A declining future.
- **fEeZhVkvywI** chapters: 0s How to Escape YouTube Shorts Jail; 38s 0 View Jail; 117s 1k View Jail; 304s 10k View Jail; 627s 30k
  View Jail.
- **W7L2rZVyYmY** chapters: 0s AI avatar channels are taking over YouTube; 16s Meet Elias Yoder, the fake Amish YouTuber; 56s The
  audience gold mine; 63s How faceless YouTube died; 91s Why viewers over 55 are a cheat code; 145s The real business: the $47 Amish
  Home Savings Manual; 199s The man behind Elias; 231s The takeover: more AI avatars in every niche; 271s The formula: (cut).

## Ricks Clips (named in 7 tutorial titles in raw/velio 30/31 and in -fgNFJCQZGk's description; other tutorials name Beanie Survives, Zelva Studios or Axen)

- Search page `results?search_query=ricks+clips`, first channel: handle `/@RicksClips3000`, "246 thousand subscribers".
- `/@RicksClips3000/about`: subscriberCountText = 246K subscribers; viewCountText = 496,732,350 views; joinedDateText = Joined Aug
  27, 2025; videoCountText = 152 videos.
- `/@RicksClips3000/shorts`, first 12 tiles (as listed): The Spike Effect 1.6 million; The Strangest Tree of World War I 475
  thousand; Why Astronauts Can't Flush in Space 1.2 million; The Prisoner Who Tunneled Into a Bank 1.3 million; Why Samurai Feared
  The Flying Thunder 1.8 million; The Instinct That Makes You Crash 14 million; How Mine Salting Worked 8 million; How One Cart
  Stopped an Entire Army 11 million; Why Drivers Started Filming The Road 6.1 million; This Shape Saved Roller Coasters 15 million;
  The Pink Prison Cell Experiment 12 million; Why Perfect Railroads Don't Work 34 million.

## Web articles (single source each)

- **MrBeast's AI post:** TechCrunch, Sarah Perez, 6 Oct 2025,
  https://techcrunch.com/2025/10/06/mrbeast-says-ai-could-threaten-creators-livelihoods-calling-it-scary-times-for-the-industry
  (fetched by a web-fetch agent). The post was made "On Monday", the article's date line being 6 Oct 2025. The article quotes only
  "Scary times"; the rest is paraphrase: he wondered how AI-generated videos could affect the "millions of creators currently making
  content for a living". The comments "follow the recent launch of OpenAI's Sora 2". That summer he faced backlash for an AI
  thumbnail tool, removed it from Viewstats and said he would replace it with links to human artists. **The full post text was
  not read.**
- **Kai Cenat x Amazon:** web-search summary only (Variety via several outlets; Axios 8 Dec 2026). Multiyear deal announced 8 Dec
  2026; "$125 million" is a Variety source's ceiling, which Amazon's rep called "not accurate". No primary page was read: single-source.

## Added after the cold read (same 18 Dec page read, second fetch of W7L2rZVyYmY)

- **W7L2rZVyYmY description opens (verbatim, cut at 250 characters by the read):** "Download TubeAvatar at
  https://tubelab.net/tubeavatar Get help in our Discord community https://discord.gg/wT6UQAkxZR Subscribe to the Newsletter at
  https://newsletter.tubelab.net/ Try TubeLab's Niche Finder at https://tubelab.net/youtube-niche-finde". Its length was not read
  from the page; Velio gives 417 s (`../velio/17`).

- **Fiwp4CQm2uk description opens (verbatim, from the same 18 Dec read):** "In this tutorial, I'll show you why copying successful
  animation channels isn't enough — and how to find better niches, write engaging". It is itself a tutorial.
- **-fgNFJCQZGk description opens (verbatim, from the same 18 Dec read):** "In this tutorial, I'll show you how to recreate this
  animation style using FREE AI tools, one simple master prompt, and absolutely NO CO".
- **Fetch count:** 24 in-page fetches across 2 tabs of his signed-in Claude-in-Chrome (8 JavaScript calls): the 9-video list twice,
  RFahjn6vfYY once more, the "ricks clips" search page twice, W7L2rZVyYmY, and @RicksClips3000's /shorts and /about pages.

## Premise check for "MrBeast Was Right About YouTube" (20 Dec, before the recording script)
- One standard web search (20 Dec). Gizmodo and eWeek give the full post text, matching each other: "When AI videos are just as good as normal videos, I wonder what that will do to YouTube and how it will impact the millions of creators currently making content for a living", then "scary times". Posted on X in early October 2025 (Sportskeeda and LatestLY: 5 Oct 2025; TechCrunch's article is dated 6 Oct). Sources: https://gizmodo.com/even-mrbeast-is-worried-about-ai-slop-2000668425 , https://www.eweek.com/news/mrbeast-warns-scary-times-ai-youtube/ , https://techcrunch.com/2025/10/06/mrbeast-says-ai-could-threaten-creators-livelihoods-calling-it-scary-times-for-the-industry
- Tubefilter (search summary): a large share of replies called him hypocritical over his AI thumbnail tool.
- The post was not read on X itself (X needs a login); two outlets quoting the same full text is the check. The premise holds: he did warn that AI video would hit creators making content for a living.
