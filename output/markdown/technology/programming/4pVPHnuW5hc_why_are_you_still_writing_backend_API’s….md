---
title: "why are you still writing backend API’s?…"
channel: "Supabase"
video_id: "4pVPHnuW5hc"
url: "https://www.youtube.com/watch?v=4pVPHnuW5hc"
duration: "0:54"
published: "2026-02-10"
liked_at: "2026-03-23"
category: "technology"
subcategory: "programming"
tags: ["PostgREST", "PostgreSQL", "RESTful API", "Backend development", "Serverless architecture", "Database integration", "SQL queries", "Front-end data access", "API optimization", "Developer productivity"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-04-12T13:52:16"
---

# why are you still writing backend API’s?…

**Channel**: Supabase
**Duration**: 0:54
**Published**: 2026-02-10

[Watch on YouTube](https://www.youtube.com/watch?v=4pVPHnuW5hc)


## Summary

The video demonstrates how to use PostgREST to turn a PostgreSQL database into a RESTful API, allowing direct querying from the front-end without writing custom backend code.


## Key Takeaways


- PostgREST can automatically map database tables to HTTP endpoints, eliminating the need for custom API development

- Developers can execute SQL queries directly from the browser to interact with the database

- This approach allows secure, client-side access to the database without maintaining a separate backend API




## Topics


- PostgreSQL database

- RESTful API development

- Backend API alternatives

- Serverless data access




## Tags


`PostgREST` 

`PostgreSQL` 

`RESTful API` 

`Backend development` 

`Serverless architecture` 

`Database integration` 

`SQL queries` 

`Front-end data access` 

`API optimization` 

`Developer productivity`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.1s): All   you   have   to   do   is   put   PostgREST   in   front   of   your   database,   and   it   turns   your   PostgreSQL   database   directly   into   a   RESTful   API,   which   means   that   you   can   just   run   SQL   queries   directly   from   your   browser   securely.   I   have   this   to-dos   table,   and   if   I   want   to   insert   a   new   to-do,   I   would   execute   a   SQL   query   like   this.   But   I   can   actually   do   this   directly   from   my   web   app   by   making   a   POST   request   to   /to-dos.   So,   that   should   have   just   inserted   a   brand-new   row   into   my   database   from   the   client.   And   if   I   wanted   to   run   this   SELECT   statement   from   the   browser,   I   would   just   make   a   GET   request   to   /to-dos,   and   it's   the   equivalent   query   but   executed   from   the   browser.   Any   table   I   have   is   gonna   be   automatically   mapped   to   HTTP   endpoints.   So,   I   don't   need   to   write   or   maintain   my   own   API   with   custom   endpoints   for   every   single   access   pattern.   I   can   just   query   the   database   directly   from   my   front   end   using   HTTP   requests.




---


### Whisper Local



All you have to do is put post-grest in front of your database and it turns your post-grest database directly into a restful API, which means that you can just run SQL queries directly from your browser securely. I have this to-dos table and if I want to insert a new to-dos, I would execute a SQL query like this. But I can actually do this directly from my web app by making a post request to slash to-dos. So that should have just inserted a brand new row into my database from the client. And if I wanted to run this select statement from the browser, I would just make a get request to slash to-dos. And it's the equivalent query but executed from the browser. Any table I have is going to be automatically mapped to HTTP endpoints. So I don't need to write or maintain my own API with custom endpoints for every single access pattern. I can just query the database directly from my front end using HTTP requests.


---


