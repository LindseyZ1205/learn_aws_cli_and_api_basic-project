# Using boto3 for IAM Operations

> Learn to use Python SDK (boto3) to do exactly what AWS CLI does — your path from command line to programmatic access.

## Overview

In the previous mini project, you learned to use AWS CLI to manage cloud resources. AWS CLI is a great tool, but it's designed for **humans** — you type a command, see the result, then type another command.

Now imagine this scenario: your security team asks you to check all IAM users daily, find those without MFA (multi-factor authentication) enabled, and send the list to the security lead. Using CLI, you'd have to: type a command to get all users, manually copy the results to Excel, check MFA status one by one, then manually write an email... That's tedious and error-prone.

This is why we need **SDK**.

SDK stands for Software Development Kit. Simply put, SDK is a tool for **programs** to call cloud service APIs from your code. With SDK, you can write a Python script that: automatically gets all users → filters those without MFA → generates a report → sends an email. The whole workflow runs automatically on schedule, and you can go grab a coffee.

AWS officially maintains SDKs for every major programming language. Python's SDK is called **boto3**, a Python library you can install with `pip install boto3`. This tutorial teaches you how to use it.

## Learning Objectives

Many people learn programming like this: encounter a problem → Google search → copy-paste code → if it works, done. This "treat the symptom" approach is inefficient because next time you face a new problem, you have to search from scratch again.

I recommend a more efficient learning approach:

**Step 1: Get a simple example running first.** Don't try to understand everything at the start. Just get the code working, see results, build confidence. Our IAM example is exactly that — a simple starting point.

**Step 2: Go back and understand core concepts.** After the code runs, pause and think: why is it written this way? What's the underlying structure? For AWS, the core concept is the service → action → parameter three-layer structure.

**Step 3: Learn to find documentation.** Knowing where to find official docs is more useful than memorizing 100 APIs. There are too many APIs to remember anyway, but the method of finding documentation is universal.

Why is this approach efficient? Because AWS has **over 430 services** (EC2, S3, Lambda, DynamoDB...), and each service has dozens or even hundreds of actions, totaling **over 30,000 actions**. These actions do 30,000+ different things: create servers, store files, send messages, train AI models, analyze logs...

If you learn them one by one, you'll never finish. But if you master the service → action → parameter structure, you have a master key. For any future requirement, you just need to: identify the service → find the action in docs → see what parameters are needed → write code to call it.

After completing this exercise, you will be able to:

1. Understand SDK's role, knowing when to use CLI vs SDK
2. Understand boto3's core concepts: Session (manages identity) and Client (executes operations)
3. Master the conversion rules from CLI commands to boto3 calls
4. Learn to independently find any API in official documentation
5. Write code that can be verified through automated tests

## Prerequisites

Before starting, make sure you've completed the previous mini project (Configure AWS CLI), and your `~/.aws/credentials` file has a named profile configured. You also need basic Python knowledge, like understanding functions, dictionaries, and lists. If these concepts are unfamiliar, consider learning Python basics first.

Finally, ensure you've installed project dependencies. Run `mise run inst` in the project directory.

**About boto3 versioning:** Open the `pyproject.toml` file and you'll see the boto3 dependency:

```toml
dependencies = [
    "boto3>=1.42.0,<2.0.0",
    ...
]
```

Why use a version range instead of a fixed version? Because boto3 updates **very frequently** — about once per day! You can see this on the [PyPI boto3 release history](https://pypi.org/project/boto3/#history) page. Every time AWS releases new features or services, boto3 gets updated. Using a version range lets you automatically get new features and bug fixes while avoiding breaking changes from major version upgrades.

## What You'll Build

The goal of this exercise is clear: you need to implement three functions in the `boto3_iam_basics.py` file, each corresponding to a command you learned in the CLI tutorial:

| Function to Implement | Corresponding AWS CLI Command |
|---|---|
| `list_iam_users()` | `aws iam list-users` |
| `get_iam_user()` | `aws iam get-user --user-name NAME` |
| `list_user_policies()` | `aws iam list-attached-user-policies --user-name NAME` |

When done, run `mise run test`. If all tests pass, your implementation is correct.

---

## Key Concepts

### boto3 is essentially the Python version of AWS CLI

This is the most important sentence for understanding boto3. boto3 and AWS CLI call **the same AWS APIs**, just with different syntax: CLI uses command-line style (words connected by hyphens), boto3 uses Python style (words connected by underscores).

More importantly, they follow **the exact same three-layer structure**: Service → Action → Parameter.

Let's compare CLI and boto3 syntax:

```bash
# CLI style
aws iam list-users --max-items 10
#   ↑     ↑           ↑
# service action    parameter
```

```python
# boto3 style
iam_client = session.client('iam')  # select service
response = iam_client.list_users(MaxItems=10)  # call action with parameter
```

**The conversion rules are simple:**
- Service name stays the same: CLI's `iam` is boto3's `'iam'`
- Action hyphens become underscores: CLI's `list-users` becomes boto3's `list_users()`
- Parameters become PascalCase: CLI's `--max-items` becomes boto3's `MaxItems=`

Once you remember these three rules, you can "translate" any CLI command into boto3 code.

### Session: Telling AWS "Who I Am"

Before using boto3, you need to create a `Session` object. Session manages your identity: who you are (credentials) and which region you're connecting to.

```python
import boto3

# Method 1: Use default config (reads environment variables or default profile)
session = boto3.Session()

# Method 2: Use a specific named profile (recommended!)
session = boto3.Session(profile_name='yourname_admin')

# Method 3: Specify both profile and region
session = boto3.Session(
    profile_name='yourname_admin',
    region_name='us-east-1'
)
```

Remember configuring a named profile in the CLI tutorial? That profile is saved in the `~/.aws/credentials` file. In boto3, you use the `profile_name` parameter to tell Session which profile to use.

This corresponds exactly to CLI's `--profile` parameter:

```bash
# Using named profile in CLI
aws iam list-users --profile yourname_admin
```

```python
# Using named profile in boto3
session = boto3.Session(profile_name='yourname_admin')
```

### Client: Executing Specific Operations

Session only establishes identity; executing operations requires a Client. You create a Client from Session, specifying which service to use:

```python
# Create client for IAM service
iam_client = session.client('iam')

# Create client for S3 service
s3_client = session.client('s3')

# Create client for EC2 service
ec2_client = session.client('ec2')
```

With a Client, you can call various actions for that service:

```python
# Call IAM's list_users action
response = iam_client.list_users()
```

boto3's return value is a Python dictionary, with the same structure as CLI's JSON output. You need to extract the part you need from the dictionary:

```python
response = iam_client.list_users()
# response structure looks like:
# {
#     'Users': [
#         {'UserName': 'alice', 'UserId': '...', 'Arn': '...'},
#         {'UserName': 'bob', 'UserId': '...', 'Arn': '...'},
#     ],
#     'IsTruncated': False,
#     ...
# }

# Extract the Users list you need
users = response['Users']
```

### How to Find boto3 Documentation

The ability to find documentation yourself is crucial. Rather than memorizing every API's usage, remember where to find them.

boto3's official documentation is at: https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/index.html

This page lists all AWS services. There's a search box on the left where you can search service names (like "iam", "s3", "ec2").

When you enter a service's page (like IAM), you'll see all methods (actions) this service supports. Click on a method to see:

1. **Request Syntax** — how to call this method
2. **Parameters** — what parameters you can pass
3. **Response Syntax** — what the return value structure looks like
4. **Examples** — sometimes has sample code

For example, if you want to know how to use `list_users()`, visit:
https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/iam/client/list_users.html

This page tells you everything you need to know.

---

## Exercises

### Exercise 1: Familiarize Yourself with the Project Structure

Before writing code, spend a few minutes understanding the project's file structure.

Open `learn_aws_cli_and_api_basic/boto3_iam_basics.py`. You'll see three function "skeletons", each with detailed comments telling you what to do. Your task is to implement these functions.

Then open `tests/test_boto3_iam_basics.py`. This is the test file that verifies your implementation.

**Important:** At the top of the test file, you'll see two variables that need to be configured:

```python
YOUR_IAM_USER_NAME = "your_user_name_here"  # <-- Change this!
AWS_PROFILE = None  # <-- Change this if using named profile!
```

You need to:
1. Change `YOUR_IAM_USER_NAME` to your own IAM user name (the one you used in the CLI tutorial)
2. If you're using a named profile (you removed the default profile in the CLI tutorial), change `AWS_PROFILE` to your profile name, e.g., `AWS_PROFILE = "yourname_admin"`

If you don't change these values, some tests will be skipped or fail.

### Exercise 2: Implement the list_iam_users Function

Now let's write code. Open `boto3_iam_basics.py` and find the `list_iam_users` function.

This function's goal is to replicate `aws iam list-users`. Following the hints in the comments, you need to:

1. Create an IAM client from the passed Session
2. Call the client's `list_users()` method
3. Extract and return the `'Users'` list from the response dictionary

The complete implementation should look like this:

```python
def list_iam_users(boto_ses: boto3.Session) -> list:
    client = boto_ses.client('iam')
    response = client.list_users()
    return response['Users']
```

Just three lines of code. After writing it, run the test to verify:

```bash
pytest tests/test_boto3_iam_basics.py::TestListIamUsers -v
```

If you haven't modified `YOUR_IAM_USER_NAME` yet, one test will be skipped — that's normal.

### Exercise 3: Implement the get_iam_user Function

This function corresponds to `aws iam get-user --user-name NAME`. Note that CLI's `--user-name` parameter becomes `UserName` in boto3 (PascalCase).

```python
def get_iam_user(boto_ses: boto3.Session, user_name: str) -> dict:
    client = boto_ses.client('iam')
    response = client.get_user(UserName=user_name)
    return response['User']
```

Note that we return `response['User']` (singular), not `response['Users']` (plural), because this API only returns one user's information.

### Exercise 4: Implement the list_user_policies Function

This function corresponds to `aws iam list-attached-user-policies --user-name NAME`.

Note that CLI's action name `list-attached-user-policies` becomes `list_attached_user_policies` in boto3 (hyphens become underscores).

```python
def list_user_policies(boto_ses: boto3.Session, user_name: str) -> list:
    client = boto_ses.client('iam')
    response = client.list_attached_user_policies(UserName=user_name)
    return response['AttachedPolicies']
```

### Exercise 5: Run the Complete Test Suite

After implementing all three functions, it's time to run the complete tests.

First, make sure you've configured the two variables in `tests/test_boto3_iam_basics.py`:
- `YOUR_IAM_USER_NAME` — your IAM user name
- `AWS_PROFILE` — your named profile name (if you removed the default profile)

Then run the tests:

```bash
mise run test
```

If everything goes well, you should see output like this:

```
tests/test_boto3_iam_basics.py::TestListIamUsers::test_returns_list PASSED
tests/test_boto3_iam_basics.py::TestListIamUsers::test_list_not_empty PASSED
tests/test_boto3_iam_basics.py::TestListIamUsers::test_your_user_exists PASSED
tests/test_boto3_iam_basics.py::TestGetIamUser::test_returns_dict PASSED
tests/test_boto3_iam_basics.py::TestGetIamUser::test_user_has_correct_name PASSED
tests/test_boto3_iam_basics.py::TestListUserPolicies::test_returns_list PASSED
tests/test_boto3_iam_basics.py::TestListUserPolicies::test_admin_has_policies PASSED
```

Congratulations! You've successfully replicated all CLI tutorial operations using boto3.

### Exercise 6: Find Documentation Independently

This exercise helps you practice finding documentation independently.

**Task:** Find out how to use boto3 to list all S3 buckets.

**Hints:**
1. Open the boto3 documentation homepage: https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/index.html
2. Search for "s3" in the left sidebar
3. Enter the S3 service page and find the `list_buckets` method

Once found, verify in Python REPL:

```python
>>> import boto3
>>> session = boto3.Session(profile_name='yourname_admin')
>>> s3_client = session.client('s3')
>>> response = s3_client.list_buckets()
>>> print(response['Buckets'])
```

The significance of this exercise is: finding S3 methods follows **exactly the same process** as finding IAM methods. Once you learn this process, you can find any API from any of AWS's 430+ services.

---

## Reflection: What Did We Learn?

Let's review the core content of this tutorial:

**About SDK:** CLI is for humans, SDK is for programs. When you need automation, need to chain multiple API calls together, or need to handle AWS operations in code, SDK is essential.

**About boto3:** boto3 is essentially the Python version of AWS CLI. They call the same APIs, just with different syntax. CLI's hyphens become underscores in boto3, parameter names become PascalCase.

**About Session and Client:** Session manages your identity (who's calling, which region), Client executes specific operations. Use `profile_name` when creating Session to specify which credentials to use.

**About finding documentation:** Knowing where to find information is more important than memorizing all APIs. Official documentation is the most authoritative source.

The most important takeaway is: **mastering the service → action → parameter structure gives you the key to AWS's 30,000+ APIs.** For any future AWS requirement, your approach should be:

1. Which service is this about?
2. What action do I need? (Search in docs)
3. What parameters does this action need? What does it return?
4. Write code to call it

This is learning by "teaching to fish" rather than "giving fish."

---

## Mentor's Note

I've seen many people learn boto3 like this: encounter a need → Google search → copy-paste some code → if it works, done. The problem with this approach is that you're always "reactive" — every time you face a new need, you have to search from scratch, and the code you find may not fit your scenario.

I hope this tutorial helps you build a "proactive" learning approach: understand the underlying structure, know where to find documentation, then assemble your own solutions.

With this foundation, learning any new AWS operation becomes very fast. You're not "learning 30,000 APIs" — you're "understanding 30,000 APIs with the same framework."

A few practical tips:

**CLI first, then SDK.** If you're unfamiliar with an AWS operation, try it in CLI first. CLI feedback is more direct, debugging is easier. Once you confirm the CLI command works, "translate" it to boto3 code.

**Use Python REPL.** Not sure what an API returns? Open Python, import boto3, call it directly to see. More intuitive than reading docs.

**Pass Session as a function parameter.** This is called "dependency injection" — it makes your code more flexible and easier to test. It's a good programming habit.

Next, try other services:

```python
# EC2 - list all instances
ec2 = session.client('ec2')
ec2.describe_instances()

# Lambda - list all functions
lambda_client = session.client('lambda')
lambda_client.list_functions()
```

Same pattern, different services. That's the power of understanding the structure.

---

## Quick Reference

**Creating Session and Client:**
```python
import boto3

session = boto3.Session(profile_name='yourname_admin')
iam = session.client('iam')
s3 = session.client('s3')
ec2 = session.client('ec2')
```

**CLI to boto3 Conversion:**
```
aws iam list-users                  →  iam.list_users()
aws iam get-user --user-name alice  →  iam.get_user(UserName='alice')
aws iam list-attached-user-policies →  iam.list_attached_user_policies(...)
```

**Documentation Links:**
- [boto3 All Services Index](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/index.html)
- [IAM Client Documentation](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/iam.html)

**Project Files:**
- `learn_aws_cli_and_api_basic/boto3_iam_basics.py` — Code you need to implement
- `tests/test_boto3_iam_basics.py` — Test file (remember to change `YOUR_IAM_USER_NAME`)

---

## Reference Implementation

Success in this exercise is measured by:

1. `mise run test` — all tests pass
2. You can explain how CLI commands convert to boto3 calls
3. You can independently find any API you need in boto3 documentation
