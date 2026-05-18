---
title: "Google Sheets… Your Next Database?"
channel: "Fireship"
video_id: "K6Vcfm7TA5U"
url: "https://www.youtube.com/watch?v=K6Vcfm7TA5U"
duration: "7:16"
published: "2021-06-23"
liked_at: "2021-06-28"
category: "technology"
subcategory: "programming, web development"
tags: ["google sheets", "database", "cms", "next.js", "api", "authentication", "web development", "spreadsheet", "google cloud"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:45"
---

# Google Sheets… Your Next Database?

**Channel**: Fireship
**Duration**: 7:16
**Published**: 2021-06-23

[Watch on YouTube](https://www.youtube.com/watch?v=K6Vcfm7TA5U)


## Summary

The video discusses how Google Sheets, a spreadsheet software, can be used as a lightweight, free database or headless CMS for building web applications, specifically by integrating it with the Next.js framework.


## Key Takeaways


- Google Sheets can be used as a free, easy-to-use database or headless CMS for web applications

- The video demonstrates how to fetch data from a Google Sheet and display it in a Next.js application

- Google Sheets has some limitations compared to a dedicated database, but can be a viable option for prototyping and small-scale projects

- Authenticating Google APIs can be complex, but the video explains how to use default credentials for accessing your own Google account resources




## Topics


- Using Google Sheets as a database or CMS

- Integrating Google Sheets with Next.js

- Fetching data from Google Sheets in a server-side Node.js application

- Authenticating Google APIs in a web application




## Tags


`google sheets` 

`database` 

`cms` 

`next.js` 

`api` 

`authentication` 

`web development` 

`spreadsheet` 

`google cloud`




## Transcripts



### Elevenlabs Api


*Speakers detected: 2*




**Speaker 0** (0.1s): What   if   I   told   you   there   is   a   database   that   is   100%   free,   has   a   world-class   admin   UI,   and   almost   everybody   in   the   world   knows   how   to   use   it?


**Speaker 1** (7.5s): That's   impossible.


**Speaker 0** (8.5s): Believe   or   not,   Google   Sheets,   the   spreadsheet   software,   can   be   used   as   a   lightweight   database   or   headless   CMS   as   the   data   layer   in   your   application   stack,   and   that's   exactly   what   I'll   show   you   how   to   do   today   by   integrating   Google   Sheets   with   Next.js.   In   the   process,   you'll   learn   how   to   easily   fetch   data   from   a   Google   Sheet   in   any   server-side   Node.js   application,   which   also   opens   the   door   to   connecting   hundreds   of   other   Google   APIs   to   your   server.   If   you're   new   here,   like   and   subscribe,   and   follow   along   with   the   full   write-up   on   Fireship.io.   But   before   you   get   too   excited   about   this   amazing   old   tech,   there   are   some   important   caveats   when   using   Google   Sheets   as   your   primary   database.   First   of   all,   it   was   never   designed   to   be   an   app   database.   It's   not   going   to   be   ACID-compliant,   and   doesn't   support   joins   or   complex   queries.   Actual   data   storage   only   scales   to   five   million   cells,   and   there's   also   an   API   quota   that   limits   you   to   500   requests   per   100   seconds.   But   even   with   those   limitations,   Google   Sheets   actually   makes   a   great   little   database   for   prototyping,   and   there's   really   nothing   stopping   you   from   using   it   in   production.   If   you're   building   a   JAMstack   site,   you   could   use   it   as   a   headless   CMS,   and   it's   very   unlikely   that   you'll   ever   hit   the   API   quota   or   storage   limits,   but   most   importantly,   it's   super   easy   to   use.   So,   let's   jump   right   into   things.   The   first   step   is   to   create   a   Google   Sheet   and   add   some   data   to   it.   You'll   notice   I   have   two   columns   here,   one   for   the   title,   and   one   with   content   in   the   form   of   HTML.   Now,   to   fetch   or   query   data   from   the   sheet,   all   you   have   to   do   is   highlight   it,   and   you'll   notice   when   you   do   that,   that   it   creates   a   range   of   cells   up   here   in   the   top-left   corner.   That'll   come   into   play   later   when   we   start   making   requests   through   the   API.   Now,   in   order   to   make   the   sheet   available   to   the   app,   we   need   to   share   it   publicly.   When   you   click   the   Share   button,   it   generates   a   URL,   and   inside   that   URL,   you'll   notice   an   ID   which   is   the   ID   of   the   sheet   itself.   You'll   want   to   make   a   note   of   that   ID   for   later.   The   next   step   is   to   generate   our   Next.js   application,   and   keep   in   mind,   you   can   follow   the   same   basic   process   for   any   Node.js   server.   We   can   run   npx   create-next-app   from   the   command   line,   and   then   open   it   up   in   VS   Code.   Whenever   working   with   a   Google   API   on   the   server,   you'll   want   to   install   the   REST   client   for   your   preferred   language,   which   in   our   case   is   Node.js.   Run   npm   install   google-apis,   and   we   can   use   this   package   to   simplify   the   authentication   process   and   give   us   IntelliSense   in   VS   Code.   Now,   what   we   actually   want   to   build   in   Next   is   a   blog   that   will   give   us   a   list   of   post   titles.   Then   clicking   on   a   title   will   take   us   to   the   post   page   and   render   out   the   HTML   in   the   Google   Sheet.   That   means   we   need   two   different   components   in   Next,   which   will   live   in   the   pages/posts   directory.   The   first   one   is   the   index   page,   and   the   second   one   takes   a   dynamic   ID   parameter   which   corresponds   to   an   actual   row   in   the   spreadsheet.   For   now,   we'll   just   go   ahead   and   leave   these   files   empty,   because   before   we   can   do   anything,   we   need   to   authenticate   the   Google   API   to   our   project.   Authenticating   a   Google   API   in   a   project   is   a   very   complicated   topic,   which   you'll   find   out   if   you   try   to   read   the   official   documentation,   but   it   doesn't   really   have   to   be.   There   are   multiple   ways   to   authenticate,   but   the   two   you   should   know   about   are   application   default   credentials   and   OAuth   2.0.   In   this   demo,   we'll   be   using   default   credentials,   which   is   just   like   using   an   API   key.   The   limitation,   though,   is   that   you   only   have   access   to   resources   on   your   own   Google   account.   That   works   fine   for   us,   but   many   apps   using   Google   APIs   want   access   to   resources   owned   by   other   users,   like   for   example,   if   our   app   wanted   to   access   files   in   somebody   else's   Google   Drive.   For   apps   like   that,   the   other   user   needs   to   first   give   us   permission,   and   the   only   way   to   do   that   is   with   OAuth   2.0   authentication.   That's   beyond   the   scope   of   this   video,   but   it's   important   to   make   the   distinction,   and   if   you   want   to   learn   more,   I   have   a   pro   video   on   Fireship.io   dedicated   to   it.   Now   that   we   decided   we're   using   default   authentication,   we   can   head   over   to   the   Google   Cloud   Platform   console   to   enable   the   API.   Now,   the   Sheets   API   is   100%   free,   but   you   may   need   to   have   a   credit   card   on   file   when   creating   a   new   Google   Cloud   account.   Once   you   have   a   Google   Cloud   account   and   project   set   up,   you   can   go   to   APIs   &   services,   then   click   the   button   to   enable   APIs   &   services.   Type   "sheets"   into   the   search   bar,   then   click   the   Enable   button.   That'll   take   a   second   to   enable,   then   click   Manage.   From   there,   you'll   see   a   tab   for   credentials.   Go   ahead   and   click   on   that   and   find   your   App   Engine   default   service   account.   Go   ahead   and   click   on   that,   and   then   you'll   find   one   more   tab   for   keys.   From   there,   you   can   generate   a   key,   which   is   just   a   .json   file   that   includes   your   credentials   and   can   authorize   another   server   to   access   APIs   and   other   resources   that   you   own   on   Google   Cloud   I'm   downloading   that   file   to   the   root   of   my   Next.js   project   as   secrets   .json,   but   it's   very   important   that   you   don't   expose   this   file   publicly.   If   someone   gets   ahold   of   it,   they'll   have   access   to   your   Google   Cloud   account,   so   make   sure   to   add   it   to   your   .gitignore   file   before   committing   this   to   a   public   repo.   Now   that   our   credentials   are   in   place,   we   need   to   make   them   available   to   our   server-side   code,   and   the   way   we   can   do   that   is   with   an   environment   variable.   The   Next.js   framework   will   automatically   find   any   environment   variables   that   you   define   in   the   .env   .local   file.   Create   that   file,   then   inside   of   it,   add   the   GOOGLE   APPLICATION   CREDENTIALS   environment   variable   and   point   it   to   the   service   account   .json.   It's   important   that   that   variable   has   that   exact   name.   In   addition,   I'm   also   adding   a   SHEET   ID   environment   variable,   which   is   the   sheet   that   I   got   from   the   URL   in   the   Google   Sheet   earlier.   And   now   we're   finally   ready   to   write   some   JavaScript   code.   We'll   first   go   into   the   post   ID   .js   file   and   import   Google   from   the   Google   APIs   package.   Now,   the   next   thing   I'll   do   is   set   up   our   server-side   code   by   exporting   an   async   function   called   getServerSideProps.   If   you're   not   familiar   with   Next.js,   I   do   have   a   video   about   that,   but   basically,   this   function   will   only   run   on   the   server,   and   its   purpose   is   to   fetch   data   or   props   that   we   can   then   use   in   the   front-end   React   component.   So   first,   we'll   fetch   the   title   and   content   for   a   given   row   on   the   server,   then   take   that   data   and   render   it   out   in   the   browser   or   client   as   HTML.   To   access   Google   Sheets   on   the   server,   we   need   to   authenticate   the   API   client.   That   can   be   done   by   awaiting   GoogleAuthGetClient   and   selecting   the   scope   that   you   want   access   to,   which   in   this   case   is   the   spreadsheets   read-only   scope.   That's   going   to   look   for   that   GOOGLE   APPLICATIONS   environment   variable   that   we   defined   earlier   to   authenticate   us.   We   can   then   use   the   return   object   to   access   the   Google   Sheets   API   by   passing   it   as   the   authParam.   And   now,   we're   ready   to   make   our   first   query   to   the   spreadsheet,   or   database,   I   mean.   We   want   to   fetch   an   individual   row   number,   which   we'll   get   from   the   URL   as   the   ID   parameter.   Then   to   make   the   request,   we   need   to   specify   a   range   of   columns   and   cells.   The   Google   Sheets   query   language   will   first   have   you   specify   a   sheet   or   table,   followed   by   an   exclamation   point,   then   the   range   of   cells   that   you   want   to   access.   For   example,   if   we   want   row   23,   we   can   say   column   A23   through   column   C23,   but   in   this   case,   we   don't   want   to   hard   code   it,   we   want   to   use   the   dynamic   ID   that   gets   passed   in   through   the   URL.   Now   we   can   make   an   actual   request   to   the   API   by   awaiting   the   sheets.spreadsheetValues.get   method.   That   method   will   take   our   range,   along   with   the   spreadsheet   ID,   which   if   you   remember   earlier,   we   set   up   as   an   environment   variable.   That'll   give   us   a   response   that   contains   the   data   we   want   for   the   UI.   The   data   is   formatted   in   an   array,   and   I'm   using   de-structuring   here   to   give   the   values   a   name   of   Title   and   Content.   Now,   at   this   point,   we   can   run   the   Next   app   by   running   npm   run   dev,   and   if   we   pull   it   up   in   the   browser   and   go   to   the   URL   of   post/three,   it   should   give   us   row   three   in   the   spreadsheet.   And   that's   what   I   would   call   some   next-level   sheet




---


### Whisper Local



What if I told you there is a database that is 100% free, has a world-class admin UI, and almost everybody in the world knows how to use it? That's impossible. Believe it or not, Google Sheets, the spreadsheet software, can be used as a lightweight database or headless CMS as the data layer in your application stack. And that's exactly what I'll show you how to do today by integrating Google Sheets with NextJS. In the process, you'll learn how to easily fetch data from a Google sheet in any server side Node.js application, which also opens the door to connecting hundreds of other Google APIs to your server. If you're new here, like and subscribe, and follow along with the full write-up on FireShip IO. But before you get too excited about this amazing old tech, there are some important caveats when using Google Sheets as your primary database. First of all, it was never designed to be an app database. It's not going to be acid compliant, and doesn't support joints or complex queries. Actual data storage only scales to 5 million cells, and there's also an API quota that limits you to 500 requests per 100 seconds. But even with those limitations, Google Sheets actually makes a great little database for prototyping, and there's really nothing stopping you from using it in production. If you're building a Jamstack site, you could use it as a headless CMS, and it's very unlikely that you'll ever hit the API quota or storage limits. But most importantly, it's super easy to use. So let's jump right into things. The first step is to create a Google sheet and add some data to it. You'll notice I have two columns here, one for the title, and one with content in the form of HTML. Now to fetch or query data from the sheet, all you have to do is highlight it, and you'll notice when you do that, that it creates a range of cells up here in the top left corner. That'll come into play later when we start making requests through the API. Now in order to make the sheet available to the app, we need to share it publicly. When you click the Share button, it generates a URL, and inside that URL, you'll notice an ID, which is the ID of the sheet itself. You'll want to make a note of that ID for later. The next step is to generate our next JS application. And keep in mind, you can follow the same basic process for any Node.js server. We can run NPX, create next app from the command line, and then open it up in VS Code. Whenever working with a Google API on the server, you'll want to install the rest client for your preferred language, which in our case is Node.js. Run NPM install, Google APIs, and we can use this package to simplify the authentication process and give us IntelliSense and VS Code. Now what we actually want to build next is a blog that will give us a list of post titles. Then clicking on a title will take us to the post page and render out the HTML in the Google sheet. That means we need two different components next, which will live in the pages slash post directory. The first one is the index page, and the second one takes a dynamic ID parameter, which corresponds to an actual row in the spreadsheet. For now, we'll just go ahead and leave these files empty. Because before we can do anything, we need to authenticate the Google API to our project. Between a Google API and a project is a very complicated topic, which you'll find out if you try to read the official documentation. But it doesn't really have to be. There are multiple ways to authenticate, but the two you should know about are application default credentials and OAuth 2. In this demo, we'll be using default credentials, which is just like using an API key. The limitation though, is that you only have access to resources on your own Google account. That works fine for us, but many apps using Google APIs want access to resources owned by other users. Like for example, if our app wanted to access files and somebody else's Google drive. For apps like that, the other user needs to first give us permission, and the only way to do that is with OAuth 2 authentication. That's beyond the scope of this video, but it's important to make the distinction, and if you want to learn more, I have a pro video on FireshipIO dedicated to it. Now that we decided we're using default authentication, we can head over to the Google Cloud Platform Console to enable the API. Now the Sheets API is 100% free, but you may need to have a credit card on file when creating a new Google Cloud account. Once you have a Google Cloud account and project set up, you can go to APIs and services, then click the button to enable APIs and services. Type Sheets into the search bar, then click the enable button. That'll take a second to enable, then click Manage. From there you'll see a tab for credentials, go ahead and click on that, and find your app engine default service account. Go ahead and click on that, and then you'll find one more tab for keys. From there you can generate a key, which is just a JSON file that includes your credentials, and can authorize another server to access APIs and other resources that you own on Google Cloud. I'm downloading that file to the root of my next JS project as secrets.json, but it's very important that you don't expose this file publicly. If someone gets a hold of it, they'll have access to your Google Cloud account, so make sure to add it to your Git Ignore file before committing this to a public repo. Now that our credentials are in place, we need to make them available to our server side code, and the way we can do that is with an environment variable. The next JS framework will automatically find any environment variables that you define in the .env.local file. Create that file, then inside of it, add the Google application credentials environment variable, and point it to the service account JSON. It's important that that variable has that exact name. In addition, I'm also adding a sheet ID environment variable, which is the sheet that I got from the URL and the Google sheet earlier, and now we're finally ready to write some JavaScript code. We'll first go into the postid.js file and import Google from the Google APIs package. Now the next thing I'll do is set up our server side code by exporting an async function called Git server side props. If you're not familiar with next JS, I do have a video about that, but basically this function will only run on the server, and its purpose is to fetch data or props that we can then use in the front end React component. So first we'll fetch the title and content for a given row on the server, then take that data and render it out in the browser or client as HTML. To access Google Sheets on the server, we need to authenticate the API client. That can be done by awaiting Google Auth Git client and selecting the scope that you want access to, which in this case is the spreadsheets read only scope. That's going to look for that Google applications environment variable that we defined earlier to authenticate us. We can then use the return object to access the Google Sheets API by passing it as the auth parameter. And now we're ready to make our first query to the spreadsheet or database I mean. We want to fetch an individual row number, which we'll get from the URL as the ID parameter. Then to make the request, we need to specify a range of columns and cells. The Google Sheets query language will first have you specify a sheet or table followed by an exclamation point, then the range of cells that you want to access. For example, if we want row 23, we can say column A23 through column C23. But in this case, we don't want to hard code it. We want to use the dynamic ID that gets passed in through the URL. Now we can make an actual request to the API by awaiting the Sheets spreadsheet values get method. That method will take our range along with the spreadsheet ID, which if you remember earlier, we set up as an environment variable. That will give us a response that contains the data we want for the UI. The data is formatted in an array and I'm using destructuring here to give the values a name of title and content. Now at this point, we can run the next app by running npm run dev. And if we pull it up in the browser and go to the URL of post slash 3, it should give us row 3 in the spreadsheet. And that's what I would call some next level sheet.


---


