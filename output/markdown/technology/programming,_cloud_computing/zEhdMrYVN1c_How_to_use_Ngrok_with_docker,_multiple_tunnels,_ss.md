---
title: "How to use Ngrok with docker, multiple tunnels, ssh to local VMs"
channel: "Li Yang"
video_id: "zEhdMrYVN1c"
url: "https://www.youtube.com/watch?v=zEhdMrYVN1c"
duration: "14:13"
published: "2023-02-12"
liked_at: "2023-11-26"
category: "technology"
subcategory: "programming, cloud computing"
tags: ["ngrok", "docker", "cloud computing", "tunneling", "local development", "remote access", "web inspection", "configuration management", "cloud tools", "devops"]
transcript_sources: ["whisper_local"]
processed_at: "2026-01-29T19:59:37"
---

# How to use Ngrok with docker, multiple tunnels, ssh to local VMs

**Channel**: Li Yang
**Duration**: 14:13
**Published**: 2023-02-12

[Watch on YouTube](https://www.youtube.com/watch?v=zEhdMrYVN1c)


## Summary

The video demonstrates how to use the ngrok tool to expose local services and virtual machines to the internet, including features like running multiple tunnels, setting different entry points, and adding basic authentication.


## Key Takeaways


- ngrok can be used to create HTTP and TCP tunnels to expose local services to the internet without a domain name

- ngrok supports setting different entry point regions (e.g., Australia, Japan) for the tunnels

- ngrok allows running multiple tunnels simultaneously using a configuration file

- ngrok provides a web inspection interface to monitor the status and traffic of the tunnels




## Topics


- using ngrok to expose local services

- running multiple ngrok tunnels

- setting different entry point regions for ngrok tunnels

- monitoring ngrok tunnel status and traffic




## Tags


`ngrok` 

`docker` 

`cloud computing` 

`tunneling` 

`local development` 

`remote access` 

`web inspection` 

`configuration management` 

`cloud tools` 

`devops`




## Transcripts



### Whisper Local



Hello everyone, welcome to my channel, my name is Lee. In my previous video, I've shown you how you can use Cloud Flat Tunnel to expose your local services to the internet. If you don't have your own domain, you might not be able to use Cloud Flat Tunnel. So in today's video, I'm going to show you another tool and GROG to do the same. Let's get started. First of all, let me open my browser. Go to my blog. I'm going to follow these blog posts to show you all the features today. So let me just go to Anchrox website. Go to login. And let's go back to here. I'm going to open my terminal and then go to my local virtual machine. As you can see, currently I don't have any containers running and there is no files in the home directory. The first step we need to do is to create a Docker network called Anchrox. Next, we are going to put the off token to environment variable. Let me just copy this. And then come back to Anchrox. Get the off token. Copy. And that's it. Okay, then we can start our first Anchrox container. Let me explain what this Docker run command does. So if first it will put the environment variable, Anchrox, off token, which is the same value as the one we just put in here. Then running this Docker container on Anchrox network with name Anchrox. And then it will just use the Anchrox LPI image, running a HTTP tunnel to a services core engine eggs on the Anchrox network at pull 80. Okay, so let's just copy from back here. Run this command. Okay, it's done. So let's come back to the Anchrox website. Go to tunnels, agents. So you can see this is our first tunnel. We can open this tab. It's not working because we don't have an engine egg service in the Anchrox network. So let's start an engine service. Alright, so let's refresh. As you can see, now we have the engine services running and exposed by the Anchrox domain. Very simple. So the next feature I want to show you is running the tunnel from different entry points. If you have watched my Cloudflare video before, you can know that Cloudflare sets the entry point to the nearest location of your host machine. Cloudflare does something similar. So in my case, I mean Australia. So you can see the domain has .au here. But Anchrox also allows you to define different entry points for your needs. So for example, you can go to the regions list and go to regions. And then you can find all these locations. So in this example, I'm going to show you how you can set the entry point to JP. So let's come back here and we will just stop all the containers. Alright, so we will run this command again. This is pretty similar to the previous one. Just adding the region flag here to JP. Alright, let's come back here and do a refresh. No problem. So we can see now the domain is .jp. No problem. So if I run a engine and container again and refresh. So our application is available from the Japan entry point. So if we refresh here, we can see the previous domain doesn't work anymore because the tunnel was terminated. So this is how you can use different locations as the entry point to the application. Alright, so the next function of features I want to show you is the TCP tunnel for SSH. So let me just stop my nGrow container. And so this is very useful when you need to expose your local VM to the internet temporarily. Alright, so let's say I need to go out for a couple hours but I also want to work something on my local VM. I can use this method to expose the VM temporarily so I can access that. So the command is very similar but you can see instead of HTTP I'm using TCP here. And also this is the IP of your network gateway IP. If you have watched my other videos before, you know that in order for the Docker container to access the host, they need to go through the gateway IP, so network gateway IP. So let's come back to here and then let's try to find the gateway IP. So let's just copy here and change here to 2-3 and then come back to nGrow to refresh. Alright, so we can see the gateway IP is 172-3.0.1. So let's just copy here and change here to 2-3 and then come back to nGrow to refresh. We can see that now the tunnel is TCP tunnel and then this is domain and the ports we need to use. So let's come back to terminal, start a new window and then let's go to SSH, the username, and then you can see the domain is the same, port is different this time. So this time the port is 1.0032. If you don't have the SSH private key, you can just like that. And then you'll be able to use the password logging if your server allows you to. You can also use a SS private key. As you can see here, so I'm accessing my local VMs via the nGrow domain. Pretty straightforward. You can actually do the same with CloudflareTunnel, but the last time I checked it, it's not as straightforward as nGrow. So let me just close this window and go back to my blog post and show you the next feature is to create a tunnel to serve the local directories. So let's say you've got some files you want to share with someone, and you don't want to upload a drive or something so you can use the nGrow to do the same. So in this demo, I'm going to create a folder called IMG and then download a random picture from unsplash. And I need to stop my nGrow container. All right, so let's have a look what this does. So it looks similar instead of also mounting the local IMG folder inside a container. And then HTTP tunnel with the file and then to the IMG folder. All right, so let me do it. Now let's just come back here to a refresh. Okay, we can see we've got an HTTPS which is the HTTP tunnel again instead of the TCP one and forward to file. So let's go back here to random. So you can see this is the random picture I just got from the unsplash. Okay. All right, so these are all the features I want to show you, but as you can see every time I need to use a different function of feature, I have to stop my current agent and I'm starting new container. The reason for that is that I'm using the free plan, which means I can only run one single agent process at a time. Is there any method you can run all three at the same time? There is one which you need to use a configuration files to start all the services at the same time. So let me just quickly stop and grow and then create these configuration files. And grow.yaml. All right, so I'll just copy here. We need to change the off token. So go back here, off token. All right, so also the SSH SS, I need to change the 223. All right, so let's go back here and then copy this command. So you can see I'm mounting these Angular.yaml files inside the container at location slash ETC slash Angular.yaml and then tell Angular where to find the configuration. And then when it starts, you need to start all tunnels at the same time. Okay, pretty straightforward. Let's try it and come back to agents. All right, so as you can see, we've got three tunnels running now. So if we go to that website and click random, you can see the same pictures showing here. And this is from AU and this is from JP. Because on the configuration files, I've got region JP, right? And also the engine should work as well. So let's go there. No problem. So this is how you can run three tunnels at the same time. Of course, Angular provides so many other features that you can use. For example, you can add the host headers and also do some basic authentication. Let's say you want to expose your application by the same time you want someone to authenticate themselves before they can actually access your application. So to do that, we need to just put the basic off onto your config file. I will put it under the engine X service. So this is the username and then the password. All right, where is secure? So stop the container and run again here. All right, so refresh. Let's go to engine X now. You can see we need to enter a username and the password here. So this is how simple it is to add the basic off to your applications. There is another functions Angular provide out of walks, which is the web inspection interface. To enable it, it's very simple. Just add this one line to your configuration files. So let's do that. I'm going to change my region back to Australia. And then we need to stop the container and then start the container again. But this time because you can see the web inspection interface is listening on 4040. I need to expose my host machine 4040 port to the same map to the same listening port of the container. So let's run this command. And to find the IP address of my VM, this is the one. So I just go to 1192168.3.22 and 4040. And I can see this web inspection interface here. So you don't need to go here again. You've got all the tunnel URLs here. So we can also see the status page. We can see the tunnel URL, which is this one for the file. So if random.jpg, we can get it. We can also go to engine X and authentication ourselves. And this is the SSH SS1. So you can also inspect the traffic. So you can see I've just went to this photo slash random.jpg. So you can see the information from here. So if I go to the engine X1 and then demo, this is demo refresh several times. So we come back here, go to inspection. You can see it goes to the root, which is engine X. And then because it's the same request, it will just 304. You can go back to the status page and see all the requests you have. I just send and then to which tunnel. So I think in general, the web inspection interface is very useful. If you need to see the status of all the tunnels running. And yeah, it's quite straightforward. Okay, so that's all I want to share with you today. If you have any questions, please leave them in the comment section. I'll try my best to get back to you. Thank you for watching and see you next time. Goodbye.


---


