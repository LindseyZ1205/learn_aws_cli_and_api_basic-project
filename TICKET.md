# Learn AWS CLI and API Basic 05 - Using boto3 for IAM Operations

## Objective

Learn to use Python SDK (boto3) to perform the same IAM operations you did with AWS CLI. By the end, you'll understand how to translate CLI commands to boto3 code and know how to find documentation for any AWS API.

Read the tutorial: [Using boto3 for IAM Operations](https://github.com/easyscale-academy/learn_aws_cli_and_api_basic-project/tree/02-boto3-basics/)

> **Note:** If you cannot access the tutorial link, ask your instructor to grant you access to the teaching repository.

## Actionable Items

1. Read the tutorial to understand SDK concepts and the CLI-to-boto3 conversion rules
2. Open `tests/test_boto3_iam_basics.py` and change `YOUR_IAM_USER_NAME` to your actual IAM user name
3. Implement `list_iam_users()` in `boto3_iam_basics.py`
4. Implement `get_iam_user()` in `boto3_iam_basics.py`
5. Implement `list_user_policies()` in `boto3_iam_basics.py`
6. Run `mise run test` to verify all tests pass
7. Practice finding an API in boto3 documentation (e.g., how to list S3 buckets)

**Estimated time:** 30-45 minutes

## Checklist

- [ ] **Tutorial read** - You understand what SDK is and why it's needed
- [ ] **Test file configured** - Changed `YOUR_IAM_USER_NAME` in the test file
- [ ] **list_iam_users implemented** - Function returns a list of IAM users
- [ ] **get_iam_user implemented** - Function returns a dict with user details
- [ ] **list_user_policies implemented** - Function returns a list of attached policies
- [ ] **All tests pass** - `mise run test` shows all tests passed
- [ ] **Can find documentation** - You know how to find any boto3 API in official docs
- [ ] **Understand conversion rules** - You can explain how CLI commands map to boto3 calls

## Submission & Verification

When you're done, run `/teach-check` to verify your work against the checklist. Say "ship it" when complete to generate RESULT.md, then share the RESULT.md file GitHub link with your instructor.

## Grading Rubric

> **For instructors and /teach-check assistant** — Students may skip this section.

- **Tests pass:** Run `mise run test` (or `pytest tests/test_boto3_iam_basics.py -v`) and verify all 7 tests pass
- **Code implementation:** Check that `boto3_iam_basics.py` has actual implementations (not just `pass`)
- **Test configuration:** Verify that `YOUR_IAM_USER_NAME` in the test file has been changed from `"your_user_name_here"` to an actual username
- **Conversion understanding:** Ask student to convert this CLI command to boto3:
  - `aws s3 list-buckets`
  - Expected: `s3_client = session.client('s3')` then `s3_client.list_buckets()`
- **Documentation skill:** Ask student how they would find the boto3 method for `aws ec2 describe-instances`
  - Expected: Go to boto3 docs → search "ec2" → find `describe_instances()` method
- **Conceptual understanding:** Ask student to explain:
  - What is Session? (manages identity/credentials)
  - What is Client? (executes operations for a specific service)
  - Why use `profile_name`? (to specify which AWS credentials to use)
