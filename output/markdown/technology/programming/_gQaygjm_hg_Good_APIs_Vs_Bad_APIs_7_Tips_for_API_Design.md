---
title: "Good APIs Vs Bad APIs: 7 Tips for API Design"
channel: "ByteByteGo"
video_id: "_gQaygjm_hg"
url: "https://www.youtube.com/watch?v=_gQaygjm_hg"
duration: "5:48"
published: "2024-02-08"
liked_at: "2024-06-12"
category: "technology"
subcategory: "programming"
tags: ["api design", "restful api", "api best practices", "api development", "api security", "api versioning", "api pagination", "api reliability", "programming tutorials", "software development"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:34"
---

# Good APIs Vs Bad APIs: 7 Tips for API Design

**Channel**: ByteByteGo
**Duration**: 5:48
**Published**: 2024-02-08

[Watch on YouTube](https://www.youtube.com/watch?v=_gQaygjm_hg)


## Summary

This video provides 7 tips for designing effective, secure RESTful APIs that developers will enjoy using and companies can rely on long-term.


## Key Takeaways


- Use clear, intuitive naming conventions for APIs and their resources

- Ensure reliability through idempotent APIs that have consistent behavior on repeated calls

- Implement versioning to support backward compatibility as the API evolves

- Use pagination to control the amount of data returned and enhance performance

- Leverage query strings for sorting and filtering to make responses easy to understand

- Prioritize security by keeping sensitive information out of URLs and enforcing end-to-end encryption

- Keep cross-resource references simple and direct to make the API more developer-friendly




## Topics


- RESTful API design best practices

- API reliability and idempotency

- API versioning and backward compatibility

- API pagination and data retrieval

- API security and access control




## Tags


`api design` 

`restful api` 

`api best practices` 

`api development` 

`api security` 

`api versioning` 

`api pagination` 

`api reliability` 

`programming tutorials` 

`software development`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.2s): Crafting   effective,   secure   RESTful   APIs   can   be   tricky.   In   this   video,   we'll   explore   best   practices   for   designing   robust   APIs   that   developers   love   using   and   companies   can   rely   on   long   term.   We   use   APIs   daily,   with   most   people   not   even   realizing   it.   They   power   services   like   social   posting,   weather   checks,   ride   booking,   and   more.   APIs   drive   much   of   our   modern   app   experiences,   so   let's   dive   right   in.   Tip   number   one:   use   clear   naming.   When   building   an   API,   choose   straightforward,   logical   names.   Instead   of   get_carts_123   for   a   shopping   app,   go   with   carts_123.   The   plural   tells   API   users   they   are   dealing   with   a   group   of   resources.   Be   consistent.   Stick   with   intuitive   URLs   that   denote   collections.   It   makes   interaction   more   understandable   for   developers   tapping   into   your   API.   Tip   number   two:   ensure   reliability   through   idempotent   APIs.   Idempotency   means   making   the   same   API   call   multiple   times   has   the   same   effect   as   calling   it   once.   This   concept   is   key   for   reliable   APIs.   It   prevents   bugs   if   requests   get   retried,   which   is   common.   Typically,   POST   requests   that   create   resources   are   not   naturally   idempotent.   Sending   the   same   POST   request   twice   could   duplicate   that   resource.   We   can   add   logic   to   de-duplicate   by   requiring   a   client-generated   unique   ID   on   every   unique   request.   GET   requests   that   read   data   are   idempotent   by   default.   Repeated   GETs   return   the   same   unchanging   info.   PUT   requests   that   update   full   resources   also   tend   to   be   idempotent,   but   PATCH   is   typically   used   to   change   select   fields   within   a   resource.   For   instance,   PATCHing   to   append   to   an   array   could   add   duplicate   array   elements   if   called   multiple   times.   This   means   PATCH   may   not   be   idempotent.   Finally,   DELETE   is   idempotent,   deleting   just   once   even   if   called   repeatedly.   Later   calls   return   errors   if   already   deleted.   Tip   number   three   is   to   add   versioning.   As   your   API   grows   and   requires   update   over   time,   you   will   need   to   make   changes   without   breaking   applications   already   using   it.   A   URL   like   v1/carts_123   lets   you   introduce   new   versions,   such   as   v2,   without   impacting   your   current   API   consumers.   Versioning   allows   updating   APIs   while   supporting   backward   compatibility.   This   lets   developers   using   the   old   versions   upgrade   on   their   own   timeline.   Coordinate   changes   through   well-documented   release   notes   too.   Tip   number   four   is   to   add   pagination.   This   controls   the   amount   of   data   returned   by   APIs.   The   common   pagination   approaches   are   page   plus   offset   or   cursor-based.   Page   offset   pagination   uses   number   pages   and   page   size   limits.   For   example,   page   two   would   be   records   11   to   20   for   a   size   of   10.   This   is   simple,   but   can   be   slow   for   huge   datasets   because   the   database   has   to   count   all   rows   from   the   beginning   until   it   reaches   the   requested   page.   Cursor-based   pagination   uses   a   pointer   to   fetch   the   next   set   of   records.   It   tracks   pages   accurately,   even   with   a   high   rate   of   data   changes.   Either   approach   prevents   overwhelming   API   consumers   with   all   data   at   once.   It   enhances   performance   and   improves   user   experience.   Tip   number   five   is   to   use   clear   query   strings   for   sorting   and   filtering   API   data.   Want   users   sorted   by   sign-up   date?   Add   a   simple   sort_by=registered   parameter.   Only   need   blue   products?   Try   filter=color:blue.   What's   the   benefit?   First,   query   strings   make   response   data   easy   to   grasp.   Developer   instantly   see   the   active   filters   or   sort   orders   applied.   Second,   additional   sorting   and   filtering   criteria   are   easy   to   add   over   time   without   breaking   existing   integrations.   Third,   filtered   and   sorted   result   sets   can   be   cached   separately   for   speed.   Tip   number   six:   don't   make   security   an   afterthought   when   designing   APIs.   For   sensitive   credentials   like   API   keys,   leverage   HTTP   headers   over   URLs.   URLs   get   logged   in   server   access   log,   exposing   secret   in   plaintext.   Headers   like   Authorization   reduce   that   risk,   but   headers   can   still   leak   upstream.   So   enforce   full   TLS   encryption   for   all   traffic   to   shield   transmissions   end-to-end.   Implement   robust   access   controls.   Verify   keys   and   tokens   on   every   request   before   processing.   Security   is   a   deep   topic.   We   just   scratched   the   surface.   Make   sure   you   keep   yourself   up-to-date   with   the   latest   best   practices.   Tip   number   seven:   keep   cross-resource   references   simple.   Use   clear   linking   between   connected   resources.   Don't   clutter   things   with   long   query   strings.   For   instance,   reference   item   321   within   cart_123   through   the   clean   path   like   this.   This   avoids   messy   query   param   like   the   one   that   we   see   onscreen.   Direct   paths   make   associations   clearer   for   developer   using   your   API.   Last   tip:   plan   for   rate   limiting.   This   protects   APIs   from   overload   or   abuse.   Set   sane   request   quotas   based   on   dimensions   like   source   IP   addresses,   user   accounts,   or   endpoint   categories.   For   example,   free   tier   customers   may   get   a   thousand   requests   per   day,   and   any   single   IP   is   capped   at   20   calls   per   minute.   These   quotas   not   only   protect   the   infrastructure,   but   encourage   fair   use   as   part   of   the   service   contract   across   all   clients.   It   also   reduces   the   attacked   service   from   DDoS   attacks.   Designing   an   API   is   not   just   about   making   it   work.   It's   about   making   it   work   well   and   securely.   By   considering   RESTful   conventions   and   the   best   practices   we've   discussed,   you   will   create   APIs   that   are   not   only   robust   and   reliable,   but   also   a   pleasure   for   developers   to   work   with.   If   you   like   our   videos,   you   might   like   our   system   design   newsletter   as   well.   It   covers   topics   and   trends   in   large-scale   system   design.   Trusted   by   500,000   readers.   Subscribe   at   blog.bytebytego.com.




---


### Whisper Local



crafting effective secure rest of APIs can be tricky. In this video, we'll explore best practices for designing robust APIs that developers love using and companies can rely on long-term. We use APIs daily, with most people not even realizing it. They power services like social posting, weather checks, ride booking, and more. APIs drive much of our modern app experiences, so let's dive right in. Tip number one, use clear naming. When building an API, choose straightforward logical names. Instead of get, cart 123 for a shopping app, go with carts 123. The plural tells API users they are dealing with a group of resources. Be consistent. Stick with intuitive URL, set the note collections. It makes interaction more understandable for developers tapping into your API. Tip number two, ensure reliability is through item-pone APIs. Item-pone-C means making the same API call multiple times has the same effect as calling it once. This concept is key for reliable APIs. It prevents bugs if requests get retry, which is common. Typically, post-request that create resources are not naturally item-poten. Sending the same post-request twice could duplicate that resource. Book an ad logic to duplicate by requiring a client-generated unique ID on every unique request. Get requested read data item-pone by default. Repeated guests return the same unchanging info. Put requested update full resources also tend to be item-poten. But patch is typically used to change select fields within a resource. For instance, patching to a pen to an array could add duplicate array elements if call multiple times. This means patch may not be item-poten. Finally, delete this item-poten. Deleting just once even if call repeatedly later calls return errors if already deleted. Tip number three is to add versioning. As your API grows and requires update over time, you will need to make changes without breaking applications already using it. A URL like V1-Carts123 lets you introduce new versions such as V2 without impacting your current API consumers. Versioning allows updating APIs while supporting backward compatibility. This lets developers using the old versions upgrade on their own timeline. Go on, they changes to a well-documented release notes too. Tip number four is to add pagination. This controls the amount of data returned by APIs. The common pagination approaches a page plus offset or cursor based. Page offset pagination uses number pages and page size limits. For example, page two would be records 11 to 20 for a size of 10. This is simple but can be slow for huge data sets because the database has to count all rows from the beginning until it reaches the requested page. Cursor based pagination uses a pointer to fetch the next set of records. It tracks pages accurately even with a high rate of data changes. Either approach prevents overwhelming API consumers with all data at once. It enhances performance and improves user experience. Tip number five is to use clear query string for sorting and filtering API data. One user sorted by signup date at a simple sort by equal registered parameter. Only need blue products. Try filter equal color blue. What's the benefits? First, query strings make response data easy to grasp. Developer instantly see the active filters or sort orders applied. Second, additional sorting and filtering criteria are easy to add over time without breaking existing integrations. Third, filter and sorted results sets can be cast separately for speed. Tip number six, don't make security and afterthought when designing APIs. For sensitive credentials like API keys, leverage HTTP headers over URLs. URLs get logged in server access log, exposing secret in plain text. Hatters like authorization reduce that risk. But headers can still link upstream so enforce full TLS encryption for all traffic to shield transmissions and to end. Implementable bus access controls, verify keys and tokens and every request before processing. Security is a deep topic. We just scratch the service. Make sure you keep yourself up today with the latest best practices. Tip number seven, keep cross resource references simple. Use clear linking between connected resources. Don't clutter things with long query strings. For instance, reference items 321 within card 123 through the clean path like this. Here's a voice messy query parameter like the one that we see on screen. Direct paths make associations clear for developer using an API. Last tip, plan for ray limiting. This protects APIs from overload of views. Says saying request quotas based on dimensions like source IP addresses, user accounts, or endpoint categories. For example, free tier customers may get a thousand requests per day and any single IP is kept at 20 costs per minute. These quotas not only protect the infrastructure, but encourage fair use as part of the service contract across all clients. It also reduces the attack service from DDoS attacks. Designing API is not just about making it work. It's about making it work well and securely. By considering restful conventions and the best practices we've discussed, you will create APIs that are not only robust and reliable, but also a pleasure for developers to work with. If you like our videos, we like our system design newsletter as well. It covers topics and trends in large-scale system design trusted by 500,000 readers. Subscribe that blog.bypico.com.


---


