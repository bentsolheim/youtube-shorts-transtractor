---
title: "Have you ever used the \"column\" command in Linux?"
channel: "Veronica Explains"
video_id: "uL7KvRskeog"
url: "https://www.youtube.com/watch?v=uL7KvRskeog"
duration: "8:24"
published: "2025-01-05"
liked_at: "2025-01-12"
category: "technology"
subcategory: "linux"
tags: ["linux", "command line", "column", "text formatting", "data manipulation", "json", "sysadmin", "home lab", "awk"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:28"
---

# Have you ever used the "column" command in Linux?

**Channel**: Veronica Explains
**Duration**: 8:24
**Published**: 2025-01-05

[Watch on YouTube](https://www.youtube.com/watch?v=uL7KvRskeog)


## Summary

This video introduces the 'column' command in Linux, a tool that can be used to columnate and format messy text output from various commands, making the output more readable and easier to work with. The video covers basic usage of the column command, as well as more advanced features like table mode and JSON output.


## Key Takeaways


- The 'column' command can be used to columnate and format text output in Linux, making it more readable

- Column has a basic mode that fills columns before rows, as well as a 'table mode' that allows for more advanced formatting and manipulation

- Column can be used to convert text output to JSON format, which can be helpful for integrating data with other systems

- While column is a useful tool, for more complex data manipulation, the presenter recommends learning a more robust tool like AWK




## Topics


- Linux command line tools

- Text formatting and manipulation

- Data conversion and integration




## Tags


`linux` 

`command line` 

`column` 

`text formatting` 

`data manipulation` 

`json` 

`sysadmin` 

`home lab` 

`awk`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.2s): How   frustrating   is   it   when   you're   working   with   a   Linux   command   and   the   output   is   a   messy   wall   of   text?   I   mean,   sure,   we   might   be   able   to   grep   our   way   into   finding   what   we   need,   but   what   if   we   just   wanna   clear   up   the   output   a   little   bit?   Well,   here's   an   option   you   might   not   know   about,   the   column   command.   (instrumental music)   Greetings,   and   welcome   to   another   exciting   Little   Linux   Lesson.   (instrumental music)   I'm   Veronica,   and   today   we're   going   to   talk   about   the   column   command.   Column   is   an   incredibly   easy   tool   to   columnate   lists.   Columnate,   is   that   how   I   say   that?   And   while   it's   not   as   fully   featured   as   AWK,   which   is   a   whole   language   in   its   own   right,   column   is   a   great   tool   to   keep   handy   when   you're   dealing   on   the   fly   with   clearing   up   a   bunch   of   disorganized   output.   For   instance,   here   I   have   a   list   of   packages   overdue   for   update   on   a   test   server.   Now,   the   file   list   is   alphabetically   organized,   which   is   nice   enough,   but   it's   kind   of   annoying   to   have   to   page   or   scroll   through   all   of   this   output.   But   if   I   pipe   that   output   into   the   column   command,   it   spits   each   line   into   a   new   column.   Now   it's   much   easier   for   me   to   visually   walk   through   this   list.   By   default,   the   column   command   fills   the   column   before   filling   the   row,   but   if   you   pass   column   the   -x   option,   now   the   rows   are   filled   before   the   columns.   The   column   command   will   take   standard   input,   such   as   the   piping   that   I've   been   doing,   but   it   can   also   pass   a   filename   as   a   parameter.   So   here,   for   example,   we   can   drop   the   piping   and   just   type   "column,"   and   then   a   space,   and   then   the   filename.   That   said,   you're   probably   going   to   be   using   this   more   with   piped   standard   input,   so   for   the   rest   of   this   video,   that's   what   I'm   focusing   on.   A   more   practical   example   would   be   piping   the   results   of   a   typical   utility,   such   as   find.   Let's   say   I   wanted   to   know   what   OpenType   fonts   I   had   installed   on   my   system.   I'd   start   by   navigating   to   /user/share/fonts   with   the   cd   command,   and   then   use   the   find   command   to   list   out   all   the   OTF   files.   Now,   I   know   I   don't   have   to   explain   how   cd   and   find   work   because   I   totally   made   videos   about   those   already,   and   I'm   sure   you   took   the   time   to   watch   them.   The   output   of   the   find   command   is   another   long   list   here,   but   if   I   pipe   it   into   column,   it's   much   cleaner   and   easier   to   see.   Now,   for   most   casual   uses,   this   is   probably   all   you're   ever   going   to   do   with   the   column   command.   That   said,   where   column   can   really   shine   is   when   used   with   the   -t   option,   which   unlocks   table   mode,   giving   you   a   ton   of   options   for   working   with   more   complex   data.   Take   the   /etc/passward   file   as   an   example.   When   I   cat   out   this   file,   you'll   see   it's   an   ugly   mess.   Ugh.   Now,   again,   we   might   use   grep   if   we   know   exactly   what   information   we're   after   here,   and   that's   great.   But   what   if   we   don't   know   exactly   what   we're   after?   There   have   been   plenty   of   times   as   an   admin   where   I've   had   to   take   over   someone   else's   setup,   and   column   is   an   indispensable   tool   at   helping   make   complicated   output   like   this   a   bit   more   discoverable.   So   let's   pipe   /etc/passward   into   column,   passing   it   the   -t   option   for   table   mode.   We'll   also   have   to   specify   a   delimiter,   which   the   column   command   refers   to   as   a   separator,   and   this   will   tell   column   what   parts   of   the   text   to   break   into   separate   fields.   We   do   that   with   the   -s   option,   followed   by   the   delimiter   in   quotes.   For   /etc/passward,   we   use   a   colon   as   the   delimiter,   so   that's   what   we're   going   to   pass.   I   don't   know   about   you,   but   I   think   that   looks   a   lot   neater.   We   can   make   it   even   prettier   with   column   headers.   Column   headers   are   specified   with   the   -N   option,   with   the   N   as   uppercase.   Then   we   pass   a   comma-separated   list   of   headers.   In   this   case,   username,   PW   for   password,   and   yes,   they   use   to   store   the   password   here.   UID   for   user   ID,   GUID   for   group   ID,   a   comment   field,   a   home   directory   field,   and   the   interpreter   used   on   login,   if   applicable.   When   I   scroll   to   the   top   of   this   neat   output,   I   can   see   a   very   nice,   neat-looking   set   of   columns.   And   now   that   it's   in   a   neat   table   with   these   neat   headers,   there's   more   neat   stuff   we   can   do.   Can   you   tell   I   remember   the   -N   option   as   the   neat   option?   See,   once   we   add   the   -N   option   to   name   each   column,   we   can   use   additional   options   to   act   on   specific   columns   in   the   table.   Let's   say   we   wanna   hide   that   outdated   password   column.   Well,   with   -H,   with   the   H   as   uppercase,   we   can   do   that.   Just   add   the   PW   column   name   after   the   option   to   hide   it   from   view.   And   if   we   wanna   reorder   these   columns,   we   can   do   that   with   the   -O   option,   with   the   O   as   uppercase.   Just   rewrite   the   column   names   after   the   -O   option   in   the   order   you   want   to   see   them   in.   And   of   course,   there's   a   bunch   of   other   options   for   manipulating   the   specific   columns,   and   as   always,   the   man   page   is   your   friend.   But   before   I   go,   I   wanna   talk   about   one   other   kinda   important   option,   and   that's   JSON   output.Let's   say   you   have   a   bunch   of   data   in   one   format   that   you   need   to   put   into   JSON   for   another   system   to   ingest.   I   dealt   with   this   while   helping   customers   migrate   data   out   from   COBAL   systems   into   web-based   applications.   Well,   if   you   can   iterate   through   your   data   using   the   column   command,   turning   it   into   a   pretty   looking   table,   you   can   also   output   it   in   JSON   format   with   the   -J   flag,   with   the   J   being   uppercase.   You'll   probably   want   to   name   the   table   though,   and   you   can   do   that   easily   with   the   -n   option,   with   the   N   being   lowercase.   Then   after   that,   just   type   the   name   of   the   table.   When   the   command   runs,   it   outputs   clean,   machine-friendly   JSON.   And   now   you   can   look   like   a   hero   the   next   time   someone   needs   some   JSON   from   a   system   that   only   outputs   a   CSV.   Anyway,   that's   really   it   for   the   column   command.   Column   is   part   of   the   util/Linux   package   and   is   packaged   for   BSD,   so   chances   are   it's   on   your   system   already   or   can   easily   be   installed.   And   yes,   there's   more   you   can   do   with   the   column   command   that   I   didn't   cover   in   this   video.   But   in   my   opinion,   if   you   need   more   than   some   basic   formatting   or   on-the-fly   conversion,   I'd   really   recommend   learning   something   a   little   bit   more   robust,   like   awk.   In   fact,   maybe   I   should   just   plan   an   awk   for   absolute   beginners   video.   If   that's   something   you   wanna   see,   leave   me   a   comment.   (transition sound effect)   All   that   aside,   it's   great   having   such   a   quick   and   powerful   tool   at   your   disposal   when   you're   working   as   a   sysadmin,   a   software   dev,   or   you're   just   having   fun   home   labbing.   We   really   have   so   many   fantastic   options   for   manipulating   data   using   Linux   because   Linux   is   awesome   and   so   are   you.   One,   two,   three,   four!   (instrumental music plays)   So   should   my   next   little   Linux   lesson   be   about   grep   or   rsync?   Join   the   Patreon   or   Ko-fi   and   vote   now.




---


### Whisper Local



How frustrating is it when you're working with the Linux command and the output is a messy wall of text? I mean, sure, we might be able to grip our way in finding what we need, but what if we just want to clear up the output a little bit? Well, here's an option you might not know about, the column command. Greetings and welcome to another exciting little Linux lesson! I'm Veronica, and today we're going to talk about the column command. Column is an incredibly easy tool to columnate lists. Columnate, is that how I say that? And while it's not as fully featured as OCC, which is a whole language in its own right, column is a great tool to keep handy when you're dealing on the fly with clearing up a bunch of disorganized output. For instance, here I have a list of packages overdue for update on a test server. Now, the file list is alphabetically organized, which is nice enough, but it's kind of annoying to have to page your scroll through all of this output. But if I pipe that output into the column command, it spits each line into a new column. Now it's much easier for me to visually walk through this list. By default, the column command fills the column before filling the row. But if you pass column the dash x option, now the rows are filled before the columns. The column command will take standard input, such as the piping that I've been doing, but it can also pass a file name as a parameter. So here for example, we can drop the piping and just type column and then a space and then the file name. That said, you're probably going to be using this more with piped standard input. So for the rest of this video, that's what I'm focusing on. A more practical example would be piping the results of a typical utility such as find. Let's say I wanted to know what open type fonts I had installed on my system. I'd start by navigating to slash user slash share slash fonts with the CD command. And then use the find command to list out all the OTF files. Now I know I don't have to explain how CD and find work because I totally made videos about those already. And I'm sure you took the time to watch them. The output of the find command is another long list here. But if I pipe it into column, it's much cleaner and easier to see. Now for most casual uses, this is probably all you're ever going to do with the column command. That said, where column can really shine is when used with the dash T option, which unlocks table mode, giving you a ton of options for working with more complex data. Take the slash atc slash password file as an example. When I cut out this file, you'll see it's an ugly mess. Now again, we might use Grep if we know exactly what information we're after here. And that's great. But what if we don't know exactly what we're after? There have been plenty of times as an admin where I've had to take over someone else's setup. And column is an indispensable tool at helping make complicated output like this a bit more discoverable. So let's pipe slash atc slash password into column, passing it the dash T option for table mode. We'll also have to specify a delimiter, which the column command refers to as a separator. And this will tell column what parts of the text to break into separate fields. We do that with the dash s option followed by the delimiter in quotes. For slash atc slash password, we use a colon as the delimiter, so that's what we're going to pass. I don't know about you, but I think that looks a lot neater. We can make it even prettier with column headers. Column headers are specified with the dash n option with the n as uppercase. Then we pass a comma separated list of headers. In this case, user name Pw for password. And yes, they used to store the password here. UID for user ID, GUID for group ID, a comment field, a home directory field, and the interpreter used on login, if applicable. When I scroll to the top of this neat output, I can see a very nice neat looking set of columns. And now that it's in a neat table with these neat headers, there's more neat stuff we can do. Can you tell I remember the dash n option as the neat option? See, once we add the dash n option to name each column, we can use additional options to act on specific columns in the table. Let's say we want to hide that outdated password column. Well, with dash h with the h as uppercase, we can do that. Just add the Pw column name after the option to hide it from view. And if we want to reorder these columns, we can do that with the dash o option with the o as uppercase. Just rewrite the column names after the dash o option in the order you want to see them in. And of course, there's a bunch of other options from manipulating the specific columns. And as always, the man page is your friend. But before I go, I want to talk about one other kind of important option, and that's JSON output. Let's say you have a bunch of data in one format that you need to put into JSON for another system to ingest. I dealt with this while helping customers migrate data out from COBOL systems into web-based applications. Well, if you can iterate through your data using the column command, turning it into a pretty looking table, you can also output it in JSON format with the dash j flag with the j being uppercase. You'll probably want to name the table though, and you can do that easily with the dash n option with the n being lowercase. Then after that, just type the name of the table. When the command runs, it outputs clean machine-friendly JSON. And now you can look like a hero, the next time someone needs some JSON from a system that only outputs a CSV. Anyway, that's really it for the column command. Column is part of the util slash Linux package and is packaged for BSD, so chances are it's on your system already or it can easily be installed. And yes, there's more you can do with the column command that I didn't cover in this video. But in my opinion, if you need more than some basic formatting or on-the-fly conversion, I'd really recommend learning something a little bit more robust, like AUK. In fact, maybe I should just plan an AUK for absolute beginners video. If that's something you want to see, leave me a comment. Paul, that aside, it's great having such a quick and powerful tool at your disposal when you're working as Assistant Men, a software dev, or you're just having fun home-labbing. We really have so many fantastic options for manipulating data using Linux because Linux is awesome and so are you. One, two, three, four! So should my next little Linux lesson be about Grep or R-Sync? Join the Patreon or Kofi and vote now. Thanks for watching.


---


