---
title: "Make Claude Code give you answers, not essays"
channel: "Matt Pocock"
video_id: "I12Mf8KBT1I"
url: "https://www.youtube.com/watch?v=I12Mf8KBT1I"
duration: "1:31"
published: "2025-10-08"
liked_at: "2026-03-19"
category: "technology"
subcategory: "programming"
tags: ["claude", "prompt engineering", "language models", "ai assistant", "concision", "grammar", "readability", "usability", "output formatting"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-04-12T14:29:55"
---

# Make Claude Code give you answers, not essays

**Channel**: Matt Pocock
**Duration**: 1:31
**Published**: 2025-10-08

[Watch on YouTube](https://www.youtube.com/watch?v=I12Mf8KBT1I)


## Summary

The video demonstrates how to make the AI assistant Claude output more concise and readable responses by adding a special instruction to the prompt, sacrificing grammar for concision.


## Key Takeaways


- Adding the instruction 'Be extremely concise. Sacrifice grammar for the sake of concision' to prompts can make Claude's responses much more readable and easy to work with

- The concise responses provide key information in a more direct and succinct format, compared to longer and more grammatically correct responses

- This approach allows the user to get the necessary information quickly, while still being able to ask follow-up questions if needed




## Topics


- Prompt engineering for language models

- Improving readability and usability of AI assistant outputs

- Balancing concision and grammar in AI responses




## Tags


`claude` 

`prompt engineering` 

`language models` 

`ai assistant` 

`concision` 

`grammar` 

`readability` 

`usability` 

`output formatting`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): Here's   how   you   can   make   your   Claude   code   output,   or   really   any   agent   output,   a   lot   more   readable   and   easier   to   work   with.   Recently,   I've   been   talking   about   this   extra   little   bit   that   I   add   to   prompts   saying,   "Be   extremely   concise.   Sacrifice   grammar   for   the   sake   of   concision."   This   turns   large   prompts   into   really   nice,   human-readable   format.   And   so   I   thought   to   myself,   "Why   don't   I   add   this   into   my   Claude   code   global   claude.md   file?"   Because   then   I'll   get   much   more   concise   feedback   coming   from   Claude.   So   I   decided   to   do   a   test.   I   found   an   error   that   I   needed   Claude   to   debug   for   me,   and   I   ran   it   without   the   extra   command   to   sacrifice   its   grammar.   We   can   see   that   straightaway   it   starts   outputting   kind   of   paragraphs   for   me.   This   is   still   pretty   short   and   easy   to   scan,   but   it's   still   not   as   clean   as   it   could   be,   I   think.   In   the   concise   version,   I   get,   "ESMCJS   mismatch.   Let   me   check   the   build   output   and   config,"   very   direct.   It   starts   using   nice   little   headers   too.   "Root   cause   found.   React   19   incompatibility   with   Inc   4.1.0"   is   another   one.   Still   same   error,   but   the   biggest   difference   is   in   the   final   summary.   This   is   without   the   concise   instruction   where   it   gives   me   a   fair   chunk   of   stuff,   a   little   mini   article   to   read   here.   Whereas   in   the   concise   version,   it   really   is   just   a   few   words   here.   A   couple   of   headings,   a   little   list,   and   we   get   the   information   faster.   Now,   of   course,   if   I   need   to   follow   this   up   with   extra   questions,   I   can.   Under   the   hood,   the   LLM   still   has   the   same   understanding   of   what   it's   done,   but   I   prefer   this   concise   summary   as   the   first   thing   I   receive.   And   here's   what   I   have   in   my   claude.md   file.   "When   reporting   information   to   me,   be   extremely   concise   and   sacrifice   grammar   for   the   sake   of   concision."   Let   me   know   how   it   works   for   you.




---


### Whisper Local



Here's how you can make your Claude code output or really any agent output a lot more readable and easier to work with. Recently, I've been talking about this extra little bits that I add to prompts saying, be extremely concise, sacrifice grammar for the sake of concession. This turns large prompts into really nice human readable format. And so I thought to myself, why don't I add this into my Claude code globalclaw.md file because then I'll get much more concise feedback coming from Claude. So I decided to do a test, I found an error that I needed Claude to debug for me and I ran it without the extra command to sacrifice its grammar. We can see that straight away it starts outputting paragraphs for me. This is still pretty short and easy to scan, but it's still not as clean as it could be, I think. In the concise version, I get ESMCGS mismatch. Let me check the build output and config, very direct. It starts using nice little headers to root cause found, react to 19 incompatibility with ink 4.1.0. There's another one, still same error, but the biggest difference is in the final summary. This is without the concise instruction where it gives me a fair chunk of stuff, a little mini article to read here. Whereas in the concise version, it really is just a few words. A couple of headings, a little list, and we get the information faster. Now of course, if I need to follow this up with extra questions, I can. Under the hood, the LLM still has the same understanding of what it's done, but I prefer this concise summary as the first thing I receive. And here's what I have in my Claude.md file, when reporting information to me, be extremely concise and sacrifice grammar for the sake of a concession. Let me know how it works for you.


---


