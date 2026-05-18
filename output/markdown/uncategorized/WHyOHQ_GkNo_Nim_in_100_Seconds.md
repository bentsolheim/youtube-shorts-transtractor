---
title: "Nim in 100 Seconds"
channel: "Fireship"
video_id: "WHyOHQ_GkNo"
url: "https://www.youtube.com/watch?v=WHyOHQ_GkNo"
duration: "2:35"
published: "2022-11-03"
liked_at: "2022-11-03"
category: "uncategorized"
subcategory: ""
tags: []
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-01-29T19:59:43"
---

# Nim in 100 Seconds

**Channel**: Fireship
**Duration**: 2:35
**Published**: 2022-11-03

[Watch on YouTube](https://www.youtube.com/watch?v=WHyOHQ_GkNo)



## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.2s): Nim,   a   general-purpose   systems   programming   language   that   can   deliver   high-performance   native   apps   with   concise,   elegant   code.   It   was   created   by   Andreas   Rumpf   in   Germany   in   2005,   who   wanted   a   language   with   the   performance   of   C,   the   productivity   of   Python,   and   the   extensibility   of   Lisp.   Like   other   systems'   languages,   Nim   is   statically   typed   and   compiled.   However,   it's   unique   because   its   source   code   is   first   translated   to   a   different   language,   usually   C,   then   uses   a   compiler   like   Clang   to   convert   it   to   machine   code.   And   it   can   also   transpile   to   C++,   Objective-C,   and   even   JavaScript.   By   default,   it   uses   a   deterministic   memory   management   strategy   based   on   reference   counting,   but   this   behavior   can   be   customized   or   removed   altogether,   allowing   low-level   control   over   memory   with   pointers.   Syntactically,   it   feels   like   a   statically   typed   Python,   but   it   also   provides   extensive   support   for   metaprogramming   with   a   macro   system   that   allows   direct   access   to   the   abstract   syntax   tree,   allowing   you   to   mold   the   language   to   your   exact   needs,   much   like   the   Lisp   family   of   languages.   To   get   started,   install   it   on   your   machine,   then   create   a   new   file   ending   in   .nim.   Unlike   C,   no   main   function   is   necessary.   Use   echo   to   print   to   the   standard   output,   or   create   a   variable   with   the   var   keyword   and   follow   it   with   an   optional   type   annotation.   Variables   can   be   reassigned,   but   we   can   make   them   single   assignment   with   let,   or   use   cons   to   make   the   assigned   value   immutable.   When   writing   a   complex   statement,   like   an   if   condition,   indentation   matters,   like   Python.   This   keeps   the   code   nice   and   readable,   like   when   declaring   multiple   variables.   For   loops,   it   has   a   variety   of   built-in   iterators,   like   count_up   and   count_down,   or   you   can   use   the   iterator   keyword   along   with   yield   to   build   your   own   from   scratch.   To   define   functions   or   methods,   we   use   procedures,   which   can   take   input   arguments   and   return   a   value.   It   also   supports   closures   and   using   procedures   as   arguments   or   return   values   for   functional   programming   patterns.   However,   it's   also   possible   to   use   object-oriented   patterns   by   first   creating   a   complex   type,   which   can   then   be   instantiated   like   a   class.   And   it   also   supports   generics,   allowing   you   to   use   types   as   parameters.   What   makes   Nim   really   special,   though,   is   its   support   for   metaprogramming.   For   example,   we   can   get   the   abstract   syntax   tree   at   any   time   using   dump_tree.   With   this   information,   we   can   now   write   our   own   macros,   which   are   like   functions   that   modify   the   abstract   syntax   tree   at   compile   time.   It's   like   writing   Nim   code   that   writes   more   Nim   code   for   you.   Now,   open   the   terminal   and   use   the   compiler   to   convert   your   Nim   code   into   C   and   then   into   a   machine   code   executable,   or   use   the   JS   command   to   transpile   it   to   JavaScript.   This   has   been   Nim   in   100   seconds.   Hit   the   like   button   if   you   want   to   see   more   short   videos   like   this.   Thanks   for   watching,   and   I   will   see   you   in   the   next   one.




---


### Whisper Local



NIM, a general-purpose systems programming language that can deliver high performance native apps with concise, elegant code. It was created by Andreas Rump in Germany in 2005 who wanted a language with the performance of C, the productivity of Python, and the extensibility of Lisp. Like other systems languages, NIM is statically typed and compiled. However, it's unique because its source code is first translated to a different language. Usually C, then uses a compiler-like clang to convert it to machine code, and it can also transpile to C++, Objective-C, and even JavaScript. By default, it uses a deterministic memory management strategy based on reference counting, but this behavior can be customized or removed altogether, allowing low-level control over memory with pointers. Syntactically, it feels like a statically typed Python, but it also provides extensive support for metaprogramming with a macro system that allows direct access to the abstract syntax tree, allowing you to mold the language to your exact needs, much like the Lisp family of languages. To get started, install it on your machine, then create a new file ending in .NIM. Unlike C, no main function is necessary. Use Echo to print to the standard output, or create a variable with the var keyword, and follow it with an optional type annotation. Variables can be reassigned, but we can make them single assignment with let, or use cons to make the assigned value immutable. When writing a complex statement like an if condition, indentation matters like Python. This keeps the code nice and readable, like when declaring multiple variables. For loops, it has a variety of built-in iterators like count up and count down, or you can use the iterator keyword along with yield to build your own from scratch. To define functions or methods, we use procedures which can take input arguments and return a value. It also supports closures, and using procedures as arguments or return values for functional programming patterns. However, it's also possible to use object oriented patterns by first creating a complex type which can then be instantiated like a class, and it also supports generics allowing you to use types as parameters. What makes NIM really special though is its support for meta programming. For example, we can get the abstract syntax tree at any time using dump tree. With this information, we can now write our own macros, which are like functions that modify the abstract syntax tree at compile time. It's like writing NIM code that writes more NIM code for you. Now open the terminal and use the compiler to convert your NIM code into C, and then into a machine code executable, or use the JS command to transpile it to JavaScript. This has been NIM in 100 seconds. Hit the like button if you want to see more short videos like this. Thanks for watching, and I will see you in the next one.


---


