# Teaching Guide: Using boto3 for IAM Operations

## Learning Outcomes

By the end of this lesson, learners should be able to:

1. **Cognitive:** Explain the difference between CLI (for humans) and SDK (for programs)
2. **Cognitive:** Describe the three conversion rules from CLI to boto3 (service stays same, hyphens become underscores, parameters become PascalCase)
3. **Skill:** Create boto3 Session and Client objects to interact with AWS
4. **Skill:** Navigate boto3 documentation to find any API independently
5. **Mindset:** Adopt a "master key" approach — learning the structure rather than memorizing individual APIs

## Concept Sequence

Teach concepts in this order:

### Phase 1: Why SDK Exists

1. **CLI limitations for automation** — Start with a concrete scenario: "Your security team wants you to check all IAM users for MFA status every day." Walk through what this would look like with CLI: type command, copy results, manually process, repeat. This is tedious and error-prone.

2. **SDK as the solution** — SDK lets programs call AWS APIs. You can write code that: gets all users → filters them → generates a report → sends an email. The whole workflow runs automatically. The human goes for coffee.

3. **SDK landscape** — AWS maintains SDKs for many languages. Python's is called boto3. It's a regular Python library you install with pip. Nothing magical about it.

### Phase 2: The Core Mental Model

4. **boto3 = Python version of CLI** — This is the key insight. Both call the same AWS APIs. The only difference is syntax. If students understand CLI's three-layer structure (service/action/parameter), they already understand boto3. They just need to learn the translation rules.

5. **The three conversion rules** — Spend significant time here:
   - Service name stays the same: `iam` → `'iam'`
   - Action hyphens become underscores: `list-users` → `list_users()`
   - Parameters become PascalCase: `--max-items` → `MaxItems=`

   Give multiple examples. Have students practice converting CLI commands to boto3 code.

6. **Session and Client** — Session answers "who am I?" (credentials, region). Client answers "what service am I talking to?". The flow is: create Session → create Client from Session → call methods on Client.

### Phase 3: Hands-On Implementation

7. **Understand the task** — Have students read the function skeletons in `boto3_iam_basics.py`. Each function has hints in comments. The test file shows what's expected.

8. **Important: Configure the test file** — Students MUST change `YOUR_IAM_USER_NAME` in the test file. This is easy to forget. Some tests will skip if this isn't done, which may confuse students.

9. **Implement functions one by one** — Start with `list_iam_users()`. It's the simplest. Show the pattern:
   - Create client: `client = boto_ses.client('iam')`
   - Call method: `response = client.list_users()`
   - Extract data: `return response['Users']`

   Then let students implement the other two functions following the same pattern.

10. **Run tests incrementally** — Don't wait until the end. Run tests after each function to verify. `pytest tests/test_boto3_iam_basics.py::TestListIamUsers -v`

### Phase 4: Documentation Skills

11. **Tour of boto3 docs** — Show the service index page. Show how to find a service (left sidebar search). Show how to find a method. Show Request Syntax, Parameters, Response Syntax.

12. **Documentation challenge** — Have students find how to list S3 buckets WITHOUT telling them the method name. They should: go to docs → search s3 → find list_buckets. This is productive struggle.

13. **Reinforce the master key** — Once you know the structure, you have access to 430+ services and 30,000+ actions. You don't need to memorize — you need to know how to find.

## Common Struggles

**Struggle:** Student doesn't understand why we need SDK if CLI works
- **Signs:** Asks "Can't we just use subprocess to call CLI from Python?"
- **Intervention:** Yes, technically you can. But SDK is designed for programmatic access: proper error handling, type hints, integrated with Python data structures. subprocess is a hack. SDK is the right tool.

**Struggle:** Student forgets to change `YOUR_IAM_USER_NAME`
- **Signs:** Tests pass but some are skipped, or tests fail with "user not found"
- **Intervention:** Check the test file. Look for `"your_user_name_here"`. This must be changed to their actual IAM username.

**Struggle:** Student confuses parameter naming conventions
- **Signs:** Uses `user_name` instead of `UserName` in boto3 calls
- **Intervention:** Remind them: CLI uses `--user-name` (lowercase with hyphens), boto3 uses `UserName` (PascalCase). This is consistent across all AWS APIs.

**Struggle:** Student doesn't extract data from response correctly
- **Signs:** Returns the entire response dict instead of just the list/dict inside
- **Intervention:** Show them the response structure. `list_users()` returns `{'Users': [...], 'IsTruncated': ...}`. We only want the list, so we return `response['Users']`.

**Struggle:** Student has credential issues
- **Signs:** Gets "Unable to locate credentials" or "Access Denied" errors
- **Intervention:** Check: (1) Did they complete the CLI tutorial? (2) Is `AWS_PROFILE` set correctly? (3) Does the profile exist in `~/.aws/credentials`?

**Struggle:** Student wants to know "all the boto3 APIs"
- **Signs:** Asks for a complete list or cheat sheet
- **Intervention:** Redirect to documentation skill. There are 30,000+ APIs — no one memorizes them. What you need is the ability to find what you need. Practice that skill.

## Teaching Tips

- **Build on CLI knowledge:** Constantly reference back to the CLI tutorial. "Remember how we used `aws iam list-users`? In boto3, that becomes..."

- **Use the REPL:** Encourage students to experiment in Python REPL. It's faster feedback than writing a script. "Not sure what this returns? Try it!"

- **Let the tests guide:** The test file shows exactly what each function should return. If students are stuck, have them read the test assertions.

- **Don't skip the username configuration:** This is the #1 cause of confusion. Before they start implementing, verify they've changed `YOUR_IAM_USER_NAME`.

- **Emphasize the pattern:** All three functions follow the same pattern: create client → call method → extract data. Once they get the first one, the others should be straightforward.

- **Make documentation practice mandatory:** Exercise 6 (finding S3 API) is not optional. This is where the "master key" concept gets reinforced through experience.

## Assessment Ideas

- **Conversion check:** "Convert this CLI command to boto3: `aws ec2 describe-instances --instance-ids i-12345`"
  - Expected: `ec2 = session.client('ec2')` then `ec2.describe_instances(InstanceIds=['i-12345'])`
  - Note: `InstanceIds` is a list

- **Documentation check:** "How would you find the boto3 method for creating a Lambda function?"
  - Expected: Go to boto3 docs → search "lambda" → find `create_function()` method
  - Key: They should NOT try to guess. They should know how to find it.

- **Understanding check:** "What's the difference between Session and Client?"
  - Expected: Session manages identity (who you are, which region). Client executes operations for a specific service.

- **Practical check:** "Run `mise run test` and show me the output."
  - Looking for: All 7 tests pass
  - Red flag: Tests skipped (probably didn't change username)

- **Concept check:** "If I wanted to copy a file to S3 using boto3, what would be the general approach?"
  - Expected: Create session → create s3 client → find the right method in docs (probably `put_object` or `upload_file`) → call it with right parameters

## Session Flow Suggestion

1. **Opening (5 min):** "You've learned CLI. But what if you need to check 1000 users automatically every day?" Lead into SDK concept.

2. **Concepts (10 min):** CLI vs SDK, boto3 as "Python CLI", the three conversion rules.

3. **Session/Client explanation (5 min):** Draw the flow: Session (identity) → Client (service) → Method (action).

4. **Task overview (5 min):** Show the function skeletons, explain what each does, emphasize changing the username.

5. **Implementation (15 min):** Students implement the three functions. Help as needed.

6. **Test verification (5 min):** Run full test suite together. Celebrate passing tests.

7. **Documentation practice (10 min):** Exercise 6 — find S3 bucket listing method independently.

8. **Wrap-up (5 min):** Reinforce the "master key" concept. Preview next steps.

**Total: ~60 minutes** (adjust based on student pace)

## Key Messages to Reinforce

- "boto3 is just Python-flavored CLI. Same APIs, different syntax."
- "You don't memorize 30,000 APIs. You learn one structure and know how to find any API you need."
- "When in doubt, check the documentation. That's what professionals do."
- "The conversion rules are consistent: hyphens → underscores, parameters → PascalCase."
