# Teaching Guide: Configure AWS CLI

## Learning Outcomes

By the end of this lesson, learners should be able to:

1. **Cognitive:** Explain what APIs are and why they're necessary for cloud computing
2. **Skill:** Configure AWS CLI credentials and run basic IAM commands
3. **Skill:** Navigate AWS CLI documentation to find any command independently
4. **Mindset:** Adopt the habit of using named profiles to prevent costly mistakes
5. **Mindset:** Value "knowing how to find" over "memorizing commands"

## Concept Sequence

Teach concepts in this order:

### Phase 1: Why APIs Exist

1. **Cloud as rented infrastructure** - Start with the physical analogy: servers, storage, network. Students need to understand what cloud services actually provide before learning how to control them.

2. **API as the "hand"** - The key metaphor. Just like you use hands to operate a physical computer, APIs let you operate cloud resources remotely. Make this vivid.

3. **Why CLI first** - Explain the landscape (Console, CLI, SDK) and why CLI is the best starting point: universal, language-agnostic, scriptable, transferable.

### Phase 2: Hands-On Configuration

4. **Home directory basics** - Many students don't know what `~` or `$HOME` means. Spend time here. Show them `echo $HOME`, explain hidden folders (starting with `.`).

5. **Two files, two purposes** - `credentials` for sensitive keys, `config` for preferences. Separation of concerns. Never commit credentials to git.

6. **First successful command** - `aws iam list-users` with `[default]` profile. This is the "hello world" moment. Make sure every student gets a successful response before moving on.

### Phase 3: The Mental Model (Most Important)

7. **Service / Action / Parameter** - This is THE key concept. Spend significant time here.
   - Draw it out: `aws <service> <action> [--parameter value]`
   - Give multiple examples
   - Have students break down commands you give them
   - Have students construct commands from descriptions

8. **Documentation navigation** - Show the hierarchy: User Guide → Command Reference → Service → Action. Practice finding commands together.

9. **The challenge exercise** - Let students struggle to find the policy listing command. This is intentional productive struggle. Don't give the answer too quickly.

### Phase 4: Safety Practice

10. **Why profiles matter** - Tell a story about accidentally deleting production data. Make the risk real.

11. **Converting to named profile** - Walk through the syntax difference between `[default]` and `[profile name]` in config vs `[default]` and `[name]` in credentials.

12. **Verification** - Ensure commands fail without `--profile` flag. This is the safety feature working as intended.

## Common Struggles

**Struggle:** Student doesn't know how to edit files in terminal
- **Signs:** Asks "how do I create the file?" or gets stuck after `nano` command
- **Intervention:** Walk through nano step by step: type content, Ctrl+O, Enter, Ctrl+X. Or show VS Code option: `code ~/.aws/config`

**Struggle:** Student confuses `~` with a literal path
- **Signs:** Creates a folder literally named `~` or types path incorrectly
- **Intervention:** Demonstrate `echo $HOME`, show `ls ~`, explain that `~` is shell expansion

**Struggle:** Credentials file syntax errors
- **Signs:** AWS CLI gives "unable to locate credentials" error even after creating file
- **Intervention:** Check for common issues: spaces around `=`, missing section header `[default]`, wrong file name

**Struggle:** Student wants to memorize instead of understand structure
- **Signs:** Asks "what's the exact command for X?" without trying to figure it out
- **Intervention:** Redirect to the three-layer model. Ask them: "What service would handle X? What action sounds like what you want to do?"

**Struggle:** Confusion about profile syntax
- **Signs:** Uses `[profile default]` in credentials file or `[yourname_admin]` in config file (without `profile` prefix)
- **Intervention:** Clarify the asymmetry: config uses `[profile name]`, credentials uses just `[name]`. This is an AWS quirk, not intuitive.

## Teaching Tips

- **Start with the metaphor:** The "API as hands" metaphor is powerful. Revisit it throughout the lesson.

- **Let them struggle with Exercise 5:** The policy-finding challenge is designed to build research skills. Give hints using the three-layer model, but don't give the answer. Acceptable answers include:
  - `aws iam list-user-policies --user-name <username>` (inline policies)
  - `aws iam list-attached-user-policies --user-name <username>` (managed policies)
  - Either shows they understand the structure

- **Check for default profile removal:** This is a common skip. Explicitly verify that students removed `[default]` from both files.

- **Emphasize the "where to find" mindset:** Repeat this mantra: "You don't need to memorize commands. You need to know how to find them."

- **Use real verification:** Don't just trust students saying "it works." Have them share their terminal output or screen share.

## Assessment Ideas

- **Quick verbal check:** "Break down this command for me: `aws ec2 describe-instances --region us-west-2`"
  - Service: ec2
  - Action: describe-instances
  - Parameter: --region us-west-2

- **Practical check:** "Show me your `~/.aws/credentials` file. Does it have a `[default]` section?"

- **Research check:** "If I wanted to create an S3 bucket using CLI, how would you figure out the command?" (Looking for: go to command reference, find s3, look for create-bucket or similar)

- **Understanding check:** "Why do we recommend named profiles instead of default?" (Looking for: safety, explicit about which account, prevents accidents)

- **Policy command check:** "What command would list the policies attached to user 'alice'?"
  - Expected: `aws iam list-attached-user-policies --user-name alice` or `aws iam list-user-policies --user-name alice`
  - Key: They should identify iam (service), list-*-policies (action), --user-name (parameter)

## Session Flow Suggestion

1. **Opening (5 min):** Ask "How do you control something you can't physically touch?" Lead into API concept.

2. **Concepts (10 min):** Cover API, CLI vs Console vs SDK, three-layer hierarchy.

3. **Setup (15 min):** Walk through mise install, credential file creation, first successful command.

4. **Documentation exploration (10 min):** Tour the docs together, find a few commands as a group.

5. **Challenge exercise (10 min):** Let students find the policy command independently.

6. **Profile conversion (10 min):** Convert to named profile, verify safety feature.

7. **Wrap-up (5 min):** Reinforce the three-layer mental model. Preview what's next.

**Total: ~65 minutes** (adjust based on student pace)
