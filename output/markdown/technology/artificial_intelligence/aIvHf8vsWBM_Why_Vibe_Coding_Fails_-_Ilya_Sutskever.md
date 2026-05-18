---
title: "Why Vibe Coding Fails - Ilya Sutskever"
channel: "Dwarkesh Patel"
video_id: "aIvHf8vsWBM"
url: "https://www.youtube.com/watch?v=aIvHf8vsWBM"
duration: "0:59"
published: "2025-11-26"
liked_at: "2026-03-19"
category: "technology"
subcategory: "artificial intelligence"
tags: ["artificial intelligence", "machine learning", "model evaluation", "real-world performance", "reinforcement learning", "generalization"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-04-12T14:29:55"
---

# Why Vibe Coding Fails - Ilya Sutskever

**Channel**: Dwarkesh Patel
**Duration**: 0:59
**Published**: 2025-11-26

[Watch on YouTube](https://www.youtube.com/watch?v=aIvHf8vsWBM)


## Summary

The video discusses the disconnect between the strong performance of AI models on evaluations and their real-world limitations, using the example of 'vibe coding' where the model produces buggy code.


## Key Takeaways


- AI models can perform well on evaluations but struggle with real-world tasks

- Reinforcement learning training may make models too narrowly focused

- Inadequate generalization capabilities of AI models can contribute to this disconnect




## Topics


- AI model performance

- Limitations of current AI systems

- Challenges in real-world AI applications




## Tags


`artificial intelligence` 

`machine learning` 

`model evaluation` 

`real-world performance` 

`reinforcement learning` 

`generalization`




## Transcripts



### Elevenlabs Api


*Speakers detected: 2*




**Speaker 0** (0.3s): One   of   the   very   confusing   things   about   the   models   right   now,   they   are   doing   so   well   on   evals,   but   the   economic   impact   seems   to   be   traumatically   behind.


**Speaker 1** (9.3s): Yes.


**Speaker 0** (9.3s): It's-   it's   very   difficult   to   make   sense   of   how   can   the   model,   on   the   one   hand,   do   these   amazing   things-


**Speaker 1** (14.3s): Yeah.


**Speaker 0** (14.4s): ...   and   then   on   the   other   hand,   repeat   itself   twice   in   some   situation?   Like   an-   an   example   would   be,   let's   say   you   use   vibecoding   to   do   something,   and   then   you   get   a   bug.   And   then   you   tell   the   model,   "Can   you   please   fix   the   bug?"   And   the   model   says,   "Oh   my   God,   you're   so   right,   I   have   a   bug.   Let   me   go   fix   that."   And   it   produces   a   second   bug,   and   then   you   tell   it,   "You   have   a   second   bug."   And   it   tells   you,   "Oh   my   God,   how   could   I   have   done   it?   You   are   so   right   again,"   and   brings   back   the   first   bug.


**Speaker 1** (35.5s): Yeah.


**Speaker 0** (35.7s): And   you   can   alternate   between   those.   It   does   suggest   that   something   strange   is   going   on.   I   have   two   possible   explanations.   Maybe   RL   training   makes   the   models   a   little   bit   too   single-minded   and   narrowly   focused.   If   you   combine   this   with   generalization   of   the   models   actually   being   inadequate,   that   has   the   potential   to   explain   a   lot   of   what   we   are   seeing,   this   disconnect   between   eval   performance   and   actual   real   world   performance.




---


### Whisper Local



One of the very confusing things about the models right now, they are doing so well on evals, but the economic impact seems to be dramatically behind. It's very difficult to make sense of how can the model on the one hand do these amazing things, and on the other hand, repeat itself twice in some situation. An example would be, let's say you use vibe coding to do something, and then you get a bug. And then you tell the model, can you please fix the bug, and the model says, oh my god, you're so right, I have a bug, let me go fix that. And it uses a second bug, and then you tell it you have a second bug, and it tells you, oh my god, how could have done it, you're so right again, and brings back the first bug. And you can alternate between those. It does suggest that something strange is going on. I have two possible explanations. Maybe a real training makes the models a little bit too single-minded and narrowly focused. If you combine this with generalization of the model is actually being inadequate. That has the potential to explain a lot of what you're seeing, this disconnect between eval performance and actual real world performance.


---


