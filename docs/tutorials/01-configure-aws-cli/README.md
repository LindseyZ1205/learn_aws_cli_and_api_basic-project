# Configure AWS CLI

> Learn to configure AWS CLI and understand the service/action/parameter structure — your first step to managing cloud resources programmatically.

## Overview

Cloud services give you powerful computing resources: servers to run programs, storage for your data, and network infrastructure far superior to home connections. But how do you control these resources? Through APIs — the "hands" that let you manage your virtual infrastructure.

This mini project focuses on AWS CLI (Command Line Interface), the most universal and language-agnostic way to interact with AWS. We start here because CLI skills transfer across any environment, any programming language, and any automation tool.

## Learning Objectives

Before diving into cloud computing, you need a reliable way to communicate with cloud services. Think of it like learning to drive — before you can go anywhere interesting, you need to know how to operate the controls. AWS CLI is your steering wheel for the cloud.

By the end of this exercise, you will:

1. Understand what APIs are and why they matter for cloud computing
2. Configure AWS CLI with your credentials
3. Execute basic IAM commands to verify your setup
4. Navigate AWS CLI documentation to find any command you need
5. Understand the service/action/parameter hierarchy — the key to using any AWS command
6. Use named profiles to safely manage multiple AWS accounts

## Prerequisites

- AWS IAM User with Admin Policy (created in previous lesson)
- Access Key ID and Secret Access Key stored in LastPass
- Basic terminal/command line familiarity
- mise installed (from previous lesson)

## What You'll Build

By the end of this exercise, you'll have:

- A properly configured `~/.aws/credentials` file with a named profile
- A properly configured `~/.aws/config` file with your preferred region
- The ability to run AWS CLI commands and find documentation for any AWS service

---

## Key Concepts

### What is an API?

When you use cloud services, you're essentially renting infrastructure: computers to run your programs, hard drives to store your data, network connections much faster than your home internet.

But how do you actually control these resources? You can't physically touch AWS servers — they're in data centers around the world. This is where APIs come in.

**API (Application Programming Interface)** is the "hand" that lets you manage cloud resources. Just like you use your hands to operate a physical computer — pressing keys, clicking mouse, plugging in cables — APIs let you operate cloud resources through code and commands.

When you run an AWS CLI command, you're making an API call. The command travels over the internet to AWS servers, gets authenticated with your credentials, executes your request, and returns the result.

### What is AWS CLI?

There are several ways to interact with AWS APIs:

- **AWS Console** — Web interface, click buttons (good for exploring, bad for automation)
- **AWS CLI** — Command line tool (what we're learning today)
- **AWS SDKs** — Libraries for programming languages like Python (boto3), JavaScript, etc.

Why start with CLI?

1. **Universal** — Works the same on any operating system
2. **Language-agnostic** — No programming language required
3. **Scriptable** — Easy to automate with shell scripts
4. **Transferable** — CLI concepts apply to any cloud provider

We focus on CLI first. SDKs come later when you need programmatic access from your applications.

### The Three-Layer Hierarchy: Service / Action / Parameter

This is the most important concept in this lesson. Every AWS CLI command follows this structure:

```
aws <service> <action> [--parameter value]
```

- **Service** — Which AWS service you're talking to (iam, s3, ec2, lambda, etc.)
- **Action** — What operation you want to perform (list-users, create-bucket, etc.)
- **Parameter** — Additional options to customize the action (--user-name, --region, etc.)

Example breakdown:

```bash
aws iam list-users --max-items 10
```

- Service: `iam` (Identity and Access Management)
- Action: `list-users` (retrieve list of IAM users)
- Parameter: `--max-items 10` (limit results to 10)

Once you understand this hierarchy, you can figure out any AWS CLI command. You don't need to memorize commands — you need to know how to find them.

### Profiles: Managing Multiple AWS Accounts

In real-world scenarios, you often work with multiple AWS accounts:

- Personal account for learning
- Company development account
- Company production account
- Client accounts

**Profiles** let you switch between different sets of credentials. Without profiles, you might accidentally run a command on the wrong account — imagine deleting production data when you thought you were cleaning up a test environment.

**Strong recommendation:** Always use named profiles instead of `default`. This forces you to explicitly specify which account you're using, preventing costly mistakes.

---

## Exercises

### Exercise 1: Install AWS CLI via mise

**Goal:** Ensure AWS CLI is installed and ready to use.

**What to do:**

1. Open the `mise.toml` file in this project and notice the `aws = "latest"` line — this means AWS CLI is already configured as a project tool
2. If this is your first time cloning this repo, run:
   ```bash
   mise install
   ```
3. Verify the installation:
   ```bash
   aws --version
   ```

**What you'll notice:**

You should see output like `aws-cli/2.x.x Python/3.x.x ...`. The exact version doesn't matter — what matters is that the command runs successfully.

> **Key insight:** mise manages tool versions per-project. When you enter this directory, mise automatically activates the correct AWS CLI version.

---

### Exercise 2: Configure AWS Credentials

**Goal:** Set up your AWS credentials and config files.

**Understanding the Home Directory:**

Before we start, let's clarify where these files live:

- `~` (tilde) is a shortcut that means "my home directory"
- `$HOME` is an environment variable that points to the same location
- On Mac/Linux: typically `/Users/yourname` or `/home/yourname`
- In GitHub Codespace: `/home/codespace`

So `~/.aws/config` means "a file called `config` inside a folder called `.aws` inside my home directory."

**What to do:**

1. Retrieve your Access Key ID and Secret Access Key from LastPass

2. Read the official documentation to understand what we're configuring:
   - [CLI Configuration Basics](https://docs.aws.amazon.com/cli/v1/userguide/cli-chap-configure.html)
   - [Configuration Files](https://docs.aws.amazon.com/cli/v1/userguide/cli-configure-files.html)

3. Create the `.aws` directory if it doesn't exist:
   ```bash
   mkdir -p ~/.aws
   ```

4. Create and edit `~/.aws/config`. Here are several ways to do this:

   **Option A: Using nano (simplest for beginners)**
   ```bash
   nano ~/.aws/config
   ```
   Type the content below, then press `Ctrl+O` to save and `Ctrl+X` to exit.

   **Option B: Using VS Code (in GitHub Codespace or locally)**
   ```bash
   code ~/.aws/config
   ```
   This opens the file in VS Code where you can edit and save normally.

   **Option C: Using vim**
   ```bash
   vim ~/.aws/config
   ```
   Press `i` to enter insert mode, type content, press `Esc`, then type `:wq` to save and quit.

   **Content for `~/.aws/config`:**
   ```
   [default]
   region = us-east-1
   output = json
   ```

5. Create and edit `~/.aws/credentials` using the same method:
   ```bash
   nano ~/.aws/credentials
   ```

   **Content for `~/.aws/credentials`:**
   ```
   [default]
   aws_access_key_id = YOUR_ACCESS_KEY_HERE
   aws_secret_access_key = YOUR_SECRET_KEY_HERE
   ```
   Replace `YOUR_ACCESS_KEY_HERE` and `YOUR_SECRET_KEY_HERE` with your actual keys from LastPass.

6. Verify your configuration works:
   ```bash
   aws iam list-users
   ```

**What you'll notice:**

You should see a JSON response listing the IAM users in your account. You'll see at least one user — the one you created in the previous lesson.

> **Key insight:** AWS CLI stores credentials separately from configuration. `credentials` holds sensitive keys (never commit these to git!), `config` holds preferences like region and output format. The `.aws` folder starts with a dot, making it a "hidden" folder — use `ls -la ~` to see it.

---

### Exercise 3: Explore IAM Commands

**Goal:** Practice using AWS CLI and understand the output.

**What to do:**

1. List all IAM users in your account:
   ```bash
   aws iam list-users
   ```

2. Get detailed information about a specific user (replace `YOUR_USERNAME` with an actual username from the list):
   ```bash
   aws iam get-user --user-name YOUR_USERNAME
   ```

**What you'll notice:**

The `list-users` command returns an array of users with basic info. The `get-user` command returns detailed information about a single user, including creation date and ARN (Amazon Resource Name).

> **Key insight:** Most AWS services follow a `list-*` / `get-*` / `create-*` / `delete-*` pattern. Once you learn this pattern, you can guess commands for any service.

---

### Exercise 4: Learn to Find Documentation

**Goal:** Develop the skill to find any AWS CLI command yourself.

This is more important than memorizing commands. Knowing how to find information is more valuable than the information itself.

**What to do:**

1. Bookmark the AWS CLI main documentation:
   - [AWS CLI User Guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html)

2. Bookmark the command reference index (all services):
   - [AWS CLI Command Reference](https://docs.aws.amazon.com/cli/latest/reference/)

3. Explore the IAM service reference:
   - [IAM Commands](https://docs.aws.amazon.com/cli/latest/reference/iam/)

4. Look at a specific command's documentation:
   - [list-users Command](https://docs.aws.amazon.com/cli/latest/reference/iam/list-users.html)

**What you'll notice:**

Each command page shows:
- Description of what it does
- Synopsis (how to call it)
- Options (all available parameters)
- Examples
- Output structure

> **Key insight:** You don't need to memorize commands. You need to know where to look. For quick answers, ask AI: "I want to use AWS CLI to [do something]. What service, action, and parameters do I need?"

---

### Exercise 5: Practice Finding Commands (Challenge)

**Goal:** Apply your documentation skills to solve a real problem.

In a previous lesson, you attached a policy to your IAM user. Now figure out:

**Challenge:** What AWS CLI command would you use to see which policies are attached to your IAM user?

**Hints:**
- Think about the three-layer structure: service / action / parameter
- The service is `iam`
- What action would list policies for a user?
- What parameter would specify which user?

**How to approach this:**

1. Search the IAM command reference, or
2. Ask AI: "I want to use AWS CLI to list the policies attached to an IAM user. What command do I need?"

**Do not look for the answer.** The goal is to practice finding it yourself. When you find it, run the command to verify it works.

> **Key insight:** This is how real cloud engineers work. They don't memorize every command — they know how to find what they need quickly.

---

### Exercise 6: Switch to Named Profile

**Goal:** Configure a named profile and understand why this matters.

**What to do:**

1. Read about profiles in the documentation:
   - [Named Profiles](https://docs.aws.amazon.com/cli/v1/userguide/cli-configure-files.html#cli-configure-files-format-profile)

2. Edit `~/.aws/config` to use a named profile (replace `yourname` with your actual name):
   ```
   [profile yourname_admin]
   region = us-east-1
   output = json
   ```

3. Edit `~/.aws/credentials` similarly:
   ```
   [yourname_admin]
   aws_access_key_id = YOUR_ACCESS_KEY_HERE
   aws_secret_access_key = YOUR_SECRET_KEY_HERE
   ```

4. Remove or comment out the `[default]` sections in both files

5. Test your named profile:
   ```bash
   aws iam list-users --profile yourname_admin
   ```

**What you'll notice:**

Without the `--profile` flag, commands will fail because there's no default profile. This is intentional — it forces you to be explicit about which account you're using.

> **Key insight:** Named profiles prevent accidents. In professional environments, accidentally running commands against the wrong account can cause serious damage. Always be explicit.

---

## Reflection: What Did We Learn?

In this exercise, we covered:

- **APIs as the interface to cloud resources** — The programmatic way to control infrastructure you can't physically touch

- **AWS CLI as a universal tool** — Language-agnostic, scriptable, and transferable across environments

- **The three-layer hierarchy** — Every command is `aws <service> <action> [--parameters]`

- **Documentation skills** — Knowing where to find information is more valuable than memorizing commands

- **Named profiles for safety** — Explicitly specifying accounts prevents costly mistakes

The most important takeaway: **You don't need to memorize AWS commands.** You need to understand the service/action/parameter structure and know how to find documentation. With those two skills, you can figure out any AWS operation in minutes.

---

## Mentor's Note

**Why this exercise matters:**

I've seen many learners try to memorize AWS commands or rely entirely on copy-pasting from tutorials. Both approaches fail in real-world situations. Commands change, tutorials become outdated, and you'll face unique problems that no tutorial covers.

What separates effective cloud engineers from struggling ones is not the number of commands they've memorized — it's their ability to quickly find and apply information. The three-layer mental model (service/action/parameter) gives you a framework to understand ANY AWS command, even ones you've never seen before.

**Key insights:**

- Start with CLI before SDKs. The concepts transfer directly, and CLI is easier to experiment with
- Named profiles aren't just a best practice — they're essential protection against mistakes that could cost your company thousands of dollars
- When you're stuck, your first instinct should be "where can I find this?" not "what's the command?" The second question becomes easy once you answer the first

**Next steps:**

Once you're comfortable with basic IAM commands, try exploring other services:
- `aws s3 ls` — List S3 buckets
- `aws ec2 describe-instances` — List EC2 instances

Same pattern, different services. That's the power of understanding the structure.

---

## Quick Reference

**Configuration files:**
- `~/.aws/config` — Region, output format, profile settings
- `~/.aws/credentials` — Access keys (keep these secret!)

**Basic commands:**
```bash
aws --version                              # Check CLI version
aws iam list-users                         # List IAM users
aws iam get-user --user-name NAME          # Get user details
aws iam list-users --profile PROFILE_NAME  # Use specific profile
```

**Documentation links:**
- [AWS CLI User Guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html)
- [Command Reference (all services)](https://docs.aws.amazon.com/cli/latest/reference/)
- [IAM Commands](https://docs.aws.amazon.com/cli/latest/reference/iam/)

**Key files in this project:**
- `mise.toml` — Defines AWS CLI as a project tool

---

## Reference Implementation

This exercise focuses on configuration rather than code. Your success is measured by:

1. Running `aws iam list-users --profile yourname_admin` successfully
2. Having no `[default]` section in your credentials file
3. Being able to explain the service/action/parameter structure
