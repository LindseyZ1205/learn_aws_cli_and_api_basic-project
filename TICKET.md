# Learn AWS CLI and API Basic 04 - Configure AWS CLI

## Objective

Set up AWS CLI on your machine and learn the fundamental structure of AWS commands. By the end, you'll be able to run AWS CLI commands and know how to find documentation for any AWS service.

Read the tutorial: [Configure AWS CLI](https://github.com/easyscale-academy/learn_aws_cli_and_api_basic-project/tree/01-configure-aws-cli)

> **Note:** If you cannot access the tutorial link, ask your instructor to grant you access to the teaching repository.

## Actionable Items

1. Install AWS CLI via mise (`mise install`)
2. Configure `~/.aws/credentials` and `~/.aws/config` with your AWS keys
3. Run `aws iam list-users` to verify your setup works
4. Find the AWS CLI command to list policies attached to your IAM user (without looking at the answer)
5. Convert your configuration from `[default]` profile to a named profile (e.g., `yourname_admin`)
6. Verify the named profile works: `aws iam list-users --profile yourname_admin`

**Estimated time:** 30-45 minutes

## Checklist

- [ ] **AWS CLI installed** - Running `aws --version` shows version info
- [ ] **Credentials configured** - `~/.aws/credentials` file exists with your keys
- [ ] **Config file set up** - `~/.aws/config` file exists with region and output format
- [ ] **Basic command works** - `aws iam list-users` returns JSON with your IAM users
- [ ] **Found policy command** - You can explain how to list policies for a user (service/action/parameter)
- [ ] **Named profile configured** - No `[default]` section in credentials file
- [ ] **Named profile works** - `aws iam list-users --profile yourname_admin` succeeds
- [ ] **Understand the structure** - You can explain the service/action/parameter hierarchy

## Submission & Verification

When you're done, run `/teach-check` to verify your work against the checklist. Say "ship it" when complete to generate RESULT.md, then share the RESULT.md file GitHub link with your instructor.

## Grading Rubric

> **For instructors and /teach-check assistant** — Students may skip this section.

- **AWS CLI functional:** Student can run `aws --version` and get output
- **Authentication working:** `aws iam list-users --profile <name>` returns valid JSON response (not an error)
- **No default profile:** Check that `~/.aws/credentials` does NOT contain a `[default]` section
- **Named profile exists:** Check that `~/.aws/credentials` contains a section like `[name_admin]`
- **Policy command knowledge:** Student should be able to answer: "What command lists policies attached to a user?"
  - Expected answer structure: `aws iam list-attached-user-policies --user-name <username>` or `aws iam list-user-policies --user-name <username>`
  - Key check: Student identifies `iam` as service, knows an action like `list-attached-user-policies` or `list-user-policies`, and knows `--user-name` as the parameter
- **Conceptual understanding:** Ask student to break down a command like `aws s3 ls --profile myprofile` into service/action/parameter
  - Service: `s3`
  - Action: `ls`
  - Parameter: `--profile myprofile`
