---
title: "Auto Off Circuit"
channel: "HackMakeMod"
video_id: "IjagDMsTniw"
url: "https://www.youtube.com/watch?v=IjagDMsTniw"
duration: "1:51"
published: "2026-03-16"
liked_at: "2026-05-06"
category: "technology"
subcategory: "hardware electronics"
tags: ["electronics", "circuit", "microcontroller", "power management", "auto-off", "DIY", "hardware tutorial", "optoisolator", "transistor", "battery-powered"]
transcript_sources: ["elevenlabs_api", "whisper_local"]
processed_at: "2026-05-10T20:52:12"
---

# Auto Off Circuit

**Channel**: HackMakeMod
**Duration**: 1:51
**Published**: 2026-03-16

[Watch on YouTube](https://www.youtube.com/watch?v=IjagDMsTniw)


## Summary

This video demonstrates a simple yet clever auto-off power circuit that uses a button, transistor, and optoisolator to control device power consumption. The circuit allows a single button to both boot a microcontroller and serve as a functional input, with the system automatically powering down after a period of inactivity, making it ideal for battery-powered projects.


## Key Takeaways


- A momentary button press activates a transistor that powers on the microcontroller

- The microcontroller uses an optoisolator to keep the transistor (and itself) powered after button release

- The button transitions from a power switch to a normal input once the system is running

- A firmware timer monitors activity and pulls pin D3 low after inactivity to shut down the entire circuit

- This design is efficient for battery-powered devices as it eliminates continuous power draw




## Topics


- Circuit design and power management

- Microcontroller control and firmware logic

- Battery-powered device optimization

- Button debouncing and input handling

- Optoisolator and transistor functionality




## Tags


`electronics` 

`circuit` 

`microcontroller` 

`power management` 

`auto-off` 

`DIY` 

`hardware tutorial` 

`optoisolator` 

`transistor` 

`battery-powered`




## Transcripts



### Elevenlabs Api


*Speakers detected: 1*




**Speaker 0** (0.4s): All   right,   I   wanna   show   you   this   little   circuit   right   here.   This   is   a   simple   auto-off   power   circuit.   It   looks   kinda   complicated,   but   it's   really   kinda   simple   and   straightforward.   If   you've   seen   our   little   spaceDrop   soldering   kit,   this   is   the   circuit   that   powers   it.   The   button   doesn't   just   turn   the   device   on,   it   also   works   as   an   input   while   the   system   is   running.   Let   me   show   you   how   it   works.   When   I   press   the   button,   it   temporarily   turns   on   a   transistor.   That   transistor   completes   the   power   path   and   allows   the   microcontroller   to   boot   up.   That   lets   us   control   the   whole   device   with   a   single   transistor.   Now,   here's   the   trick.   When   the   microcontroller   boots   up,   the   firmware   immediately   sets   pin   D3   high.   That   signal   goes   through   a   resistor   into   an   optoisolator.   The   optoisolator   then   drives   the   transistor   and   keeps   it   turned   on.   So   even   after   I   release   the   button,   the   circuit   stays   powered.   The   microcontroller   is   holding   it   high,   keeping   the   circuit   powered.   At   that   point,   the   system   is   fully   running.   The   button   now   becomes   a   functional   input,   not   just   a   power   button.   In   this   demo,   I   have   the   blue   LED   on   an   output   responding   to   the   button   every   time   I   press   it,   just   so   you   can   see   how   it   works.   Meanwhile,   the   code   is   running   a   timer.   As   long   as   there's   activity,   the   system   stays   on.   But   after   about   five   seconds   of   inactivity,   the   firmware   pulls   D3   low.   When   that   happens,   the   optoisolator   turns   off,   the   transistor   shuts   down,   and   the   whole   circuit   powers   itself   off.   So   the   button   does   two   jobs.   First,   it   boots   the   system.   Second,   it   becomes   a   normal   input,   and   this   gives   us   a   really   clean   way   to   build   battery-powered   projects   where   the   device   turns   on   and   turns   itself   off   when   we're   done.   The   good   news   is   our   spaceDrop   kits   are   back   in   stock.




---


### Whisper Local



Alright, I want to show you this little circuit right here. This is a simple auto off power circuit. It looks kind of complicated, but it's really kind of simple and straightforward. If you've seen our little space drop soldering kit, this is the circuit that powers it. The button doesn't just turn the device on, it also works as an input while the system is running. Let me show you how it works. When I press the button, it temporarily turns on a transistor. That transistor completes the power path and allows the microcontroller to boot up. That lets us control the whole device with a single transistor. Now here's the trick. When the microcontroller boots up, the firmware immediately sets pin D3 high. That signal goes through a resistor into an opto isolator. The opto isolator then drives the transistor and keeps it turned on. So even after I release the button, the circuit stays powered. The microcontroller is holding it high, keeping the circuit powered. At that point, the system is fully running. The button now becomes a functional input, not just a power button. In this demo, I have the blue LED on an output responding to the button every time I press it, just so you can see how it works. Meanwhile, the code is running a timer. As long as there's activity, the system stays on. But after about 5 seconds of inactivity, the firmware pulls D3 low. And that happens, the opto isolator turns off. The transistor shuts down, and the whole circuit powers itself off. So the button does two jobs. First, it boots the system. Second, it becomes a normal input. And this gives us a really clean way to build battery powered projects where the device turns on and turns itself off when we're done. The good news is, our space drop kits are back in stock.


---


