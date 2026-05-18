---
title: "How to Create EKS Cluster Using Terraform + IAM Roles for Service Accounts & EKS Cluster Autoscaler"
channel: "Anton Putra"
video_id: "MZyrxzb7yAU"
url: "https://www.youtube.com/watch?v=MZyrxzb7yAU"
duration: "16:16"
published: "2021-12-27"
liked_at: "2022-03-01"
category: "technology"
subcategory: "programming"
tags: ["aws", "eks", "kubernetes", "terraform", "iam", "autoscaler", "load-balancer", "devops", "cloud-infrastructure", "tutorial"]
transcript_sources: ["whisper_local"]
processed_at: "2026-01-29T19:59:45"
---

# How to Create EKS Cluster Using Terraform + IAM Roles for Service Accounts & EKS Cluster Autoscaler

**Channel**: Anton Putra
**Duration**: 16:16
**Published**: 2021-12-27

[Watch on YouTube](https://www.youtube.com/watch?v=MZyrxzb7yAU)


## Summary

The video tutorial demonstrates how to create an Amazon EKS (Elastic Kubernetes Service) cluster using Terraform, configure IAM roles for Kubernetes service accounts, and set up the EKS Cluster Autoscaler.


## Key Takeaways


- Create an AWS VPC with public and private subnets using Terraform

- Provision an EKS cluster and worker nodes with IAM roles and policies

- Set up an OpenID Connect provider to grant IAM permissions to Kubernetes service accounts

- Deploy a sample application and expose it using public and private load balancers

- Configure the EKS Cluster Autoscaler to automatically scale the cluster based on load




## Topics


- AWS Kubernetes (EKS) cluster provisioning

- Terraform infrastructure as code

- IAM roles and policies for Kubernetes

- Kubernetes service account permissions management

- Kubernetes load balancer configuration




## Tags


`aws` 

`eks` 

`kubernetes` 

`terraform` 

`iam` 

`autoscaler` 

`load-balancer` 

`devops` 

`cloud-infrastructure` 

`tutorial`




## Transcripts



### Whisper Local



In this video, we will create EKS Cluster using Terraform. You can use your existing VPC or create a new one from scratch following this tutorial. When the cluster is provisioned, we will also create open ID Connect provider using Terraform to be able to assign IAM roles to Kubernetes service accounts. To afterscale EKS Cluster based on the load, we will also create IAM role and use it with the afterscaler service account. I'll show you how to deploy a sample app and expose it to the internet using public load balancer. In case you want to keep your application endpoint private, we will create another Kubernetes service of type load balancer and use annotations to make it private. You can find a source code and commands in my GitHub repository. Let's start with Terraform. First, we need to create AWS provider. It allows to interact with many resources supported by AWS, such as VPC, EC2, EKS, and many others. You must configure provider with the proper credentials before using it. I already created AWS configuration file using the AWS configure command. I only need to specify the region where I want to create VPC and EKS cluster. Additionally, you can set version constraints on AWS provider and any others you wish to use in your code. The next step is to create virtual private cloud in AWS using AWS VPC resource. There is one required field that you need to provide, which is the size of your network. 10 000-16 will give you approximately 65,000 IP addresses. For your convenience, you can also give it a tag, for example, to provide internet access for your services, we need to have internet gateway in your VPC. You need to attach it to the VPC that we just created. It will be used as a default route in public subnets. Now we need to create four subnets. To meet EKS requirements, we need to have two public and two private subnets in different availability zones. Let's start with the private subnet in US East 1A zone. Also, we need to provide a Cedar block. Slash 19 gives you around 8000 IP addresses. You can use one of the online Cedar calculators to figure out the subnet size. In contrast to the VPC resource, where we provide a tag for our convenience, some of the tags on the subnets are required by EKS to function properly. The first one is just a name, which will be displayed in AWS console. The following internal ELB tag is required for Kubernetes to discover subnets, where private law balancers will be created. We will see it later in action. Also, you need to tag your subnet with a cluster equal to EKS cluster name. In this case, it's a demo. Value can be owned if you only use it for Kubernetes, or shared if you share it with other services or other EKS clusters. The next subnet is also private, but placed in different zone, US East 1B. If you run one of those online Cedar calculators, you will find that the last IP in the first subnet is 10-0-31-255. Therefore, we start this subnet with 32.0. The third subnet is public. For this one, we will use 1A zone and map public IP online is equal to true. Only needed if you want to create public Kubernetes instance groups. Each Kubernetes worker will get a public IP, which is usually not needed. Most of the time, you would use private subnets for instance groups and create public law balancers in public subnets. For law balancers, this attribute is not required. What is required is a role ELB equal to 1. This instructs Kubernetes to create public law balancers in these subnets. The last public subnet will only be different in availability zone and Cedar range. At this point, even we call these subnets private and public, they technically all private for now since we don't have any routes just yet. It's time to create not getaway. It is used in private subnets to allow services to connect to the internet. For not, we need to allocate public IP addresses first. Then we can use it in AWS not getaway resource. The important part here, you need to place it in the public subnet. That subnet must have internet getaway as a default route. By now, we have created subnets, internet getaway and not getaway. It's time to create routing tables and associate subnets with them. The first is a private routing table with a default route to not getaway. Then the public routing table with a default route to the internet getaway. To associate subnets with routing tables, we need to create table association resources for all four subnets, starting with private US East 1A. Then private US East 1B. Next, public subnets in US East 1A zone and 1B zone. Finally, we get to the EKS cluster. Kubernetes clusters managed by Amazon EKS may cost to other AWS services on your behalf to manage resources that you use with the service. For example, EKS will create after scaling group. For each instance group, if you use managed nodes. Before you can create Amazon EKS clusters, you must create I am role with the Amazon EKS cluster policy. First is I am role object that we're going to call EKS cluster demo. Then you need to attach the required I am policy to the EKS cluster demo I am role. The bare minimum configuration for the EKS cluster itself is to provide the name. In our case, it's a demo. It will be important when we get to after scaling to use exactly the name of the cluster as a tag. Then the I am role that we created for EKS. For networking, we need to provide subnets which EKS can use to create nodes and law balancers. In some resources, we use the depends on key to explicitly depend on other resources. In this case, until the I am role is ready, EKS cluster won't be created. Next, we're going to create a single instance group for Kubernetes. Similar to the EKS cluster, it requires I am role as well. In this example, we use built-in JSON encoder, Terraform function, to convert this object to JSON. When we have a role, we need to attach a few I am policies. The Amazon EKS node couplet, demon makes calls to AWS APIs on your behalf. First is Amazon EKS worker node policy. It grants access to EC2 and EKS. Then Amazon EKS CNI policy. The last I am policy that we need to attach is Amazon EC2 containing registry read only. It allows to download and run Docker images from ECR repository. Now, the node group resource. You have a lot of options here to configure your Kubernetes workers. Let's start by associating this instance group with EKS cluster. Give it a name, private nodes, and attach I am role. Then specify subnets where you want to run your nodes. In this case, we have two private subnets. If you need nodes with public IPs, just replace these IDs with public subnets. For capacity, you can use either on demand or spot instances that are much cheaper but can be taken away by AWS at any time. Then the instance type. For scaling, this will be important. By itself, EKS cluster will not auto scale your nodes. You need to deploy additional component, cluster after scalar. But to define the minimum and maximum number of nodes, you can use mean and max attributes. EKS will use this setting to create AWS after scaling group on your behalf. Then after scalar will simply adjust the desired size based on the load. Max unavailable is the desired maximum number of unavailable worker nodes during not group update. You can also create some labels and tains for your nodes. You can use labels to instruct Kubernetes scheduler to use a particular not group by using affinity or not selector. Optionally, you can add tains. They allow a node to repel a set of pods. In case you want to create a custom configuration for your Kubernetes nodes, you can use the lunch template. For example, if you need to add additional disks to your workers, we will define this object later. Here's an example to add additional EBS disk of size 50 gigabytes to each node. To manage permissions for your applications that you deploy in Kubernetes, you can either attach policies to Kubernetes nodes directly. In that case, every pod will get the same access to AWS resources. Or you can create open ID connect provider which will allow granting IME permissions based on the Serious account used by the pod. First, let's get the certificate for the EKS. Then we can create open ID provider. I have another video on how to create it using AWS console instead. I highly recommend testing the provider first before deploying the after-scaler. It can save you a lot of time. Let's create a test IME role. You need to replace the audience with the Kubernetes Serious account. We will create it in the default namespace and call it AWS test. Now create IME role. To test provider, let's give it as three permissions to list buckets. We also need to attach that policy to our test role. For our convenience, we can output to the terminal the IRAN of the created role since we would need it in the Kubernetes Serious account. All right, let's run the Terraform. Terraform you need to download all the plugins, providers, and initialize the state. Then apply to create infrastructure defined in the Terraform code. We have IRAN for the test role. To export Kubernetes config, you can use AWS EKS command, update region, and cluster name. A simple test to verify the connection is to run Kube still get services. It will give you the Kubernetes Serious from the default namespace. Next, to create port to test IME roles for service accounts. First, we're going to emit annotations to bind the service account with the role. The way it works, you create a service account and use it in your port spec. It can be anything deployment, state-for-set, or some job. We're going to use AWS CLI image provided by Amazon. To prevent exiting, let's create infinite loop. Now let's apply it. The port is running. To test, we can execute arbitrary commands from the port. In this case, just try to list S3 buckets. We got expected error, access denied. Let me show you the test IME role that we created with Terraform. In AWS, you can find it in IME section. We have cluster demo and not grouped roles. The last one, test OpenID Connect is the one that we're looking for. We have a test policy with S3 access attached to this role. Also, this is very important under Trust Relationships. You should check the name of the service account and the name space. All right, everything looks good. Now we can associate this role with the Kubernetes service account. We are OpenID Connect provider. It's very easy. You just need to specify the role IREN annotation and provide the IREN itself. You can grab it from the terminal. To avoid any issues, let's just delete everything and recreate it again. All right, we have a port back, but already with a service account that has access to S3 buckets. Let's test it now. Run the same command from the port to list buckets. Now we got a response. We can list buckets, but I don't have any in my project. It's sufficient to check access. Next, let's deploy the sample application and expose it using public and private load balancers. The first is deployment object with a base and a next image. As an example, I want to show you how to use those labels or not groups using not grouped. Here, we require this deployment object to only create ports in not groups with a role equal to general. In case you want to use tains, here is another example of how to tolerate them from the deployment. To expose application to the internet, you can create a Kubernetes service of type load balancer and use annotations to configure load balancer properties. By default, Kubernetes will create load balancer in public subnet, so you don't need to provide any additional configurations. Also, if you want a new network load balancer instead of the old classic load balancer, you can add AWS load balancer type equal to NLB. Create both deployment and service objects. We have the engine X running. Now, the service, we have the public LB with the external DNS name that can be accessed directly, or you can create a C name record. Let's find this load balancer in AWS console. It's going to be under EC2 section. It needs some time to provision. It usually takes a couple of minutes. The scheme is equal to internet facing, which indicates that it is a public load balancer. The type network is coming from the service annotation. Under availability zones, you can verify that those subnets are public. Public U.S. East 1B and Public U.S. East 1A. Sometimes, if you have a large infrastructure with many different services, you have a requirement to expose the application only within UVPC. For that, you can create a private load balancer. To make it private, you need additional annotation, AWS load balancer internal, and then provide a Cedar range. Usually, you use 0000 slash 0. So allow any services within UVPC to access it. Let's go back to the terminal and apply it. You can grab the load balancer name and find it in AWS console as well. The difference here, the scheme attribute is internal now. Also, subnets will be private. Don't forget that EKS will use subnet tags to decide where to create public and private load balancers. This one is private U.S. East 1B and private U.S. East 1A. Finally, we got to the EKS after-scaler. We will be using Open ID Connect provider to create a role and bind it with the after-scaler. Let's create a policy and role first. It's similar to the previous one, but after-scaler will be deployed in the CUBE system namespace. The name of the service account will be cluster after-scaler. Then the EKS cluster after-scaler role. We also need to grant access to the after-scaling group to adjust the desired size. Then attach it to the same EKS cluster after-scaler role and output the IRN of the role to the terminal. Let's apply the Terraform again to create those objects. That's the role IRN we will use in the CUBE 90's service account. Let's start with a service account definition. Then we need to create some air-buck policies for after-scaler. The important part is that the after-scaler version has to match with the EKS cluster version. Also, not group after-discovery must be configured properly. Those tags must be present on the after-scaling group in ad-beats. The first one is cluster after-scaler enabled and cluster after-scaler demo. The demo is EKS cluster name. You have other properties to configure if you want. You can find all the options in the documentation. Now let's check if you have proper tags. You can see that all of them are present. Let's deploy after-scaler. The port is running in CUBE system name space. Always check logs for any errors, especially access issues. It looks like we don't have any errors here. For the last demo, let's play the screen and run CUBE still-get-pots in the top window. And in the bottom, run CUBE still-get-notes. To test after-scaling, just increase the number of ports from 1 to 5. Now we have a few ports in pending state. You can describe one of the pending ports to check if it triggered after-scaling. Here is indication that after-scaler was configured properly. It will scale up the cluster to fit pending ports. Let's wait a little bit to allow the new node to join the cluster. All right, we have additional CUBE 90s node. When it becomes ready, ports will be scheduled. All ports are running now. If you scale down ports back, after-scaler will remove that node. If you want more videos like this, subscribe to my channel. Thank you for watching and I'll see you in the next video.


---


