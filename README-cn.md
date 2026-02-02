# 使用 boto3 操作 IAM

> 学习用 Python SDK (boto3) 做与 AWS CLI 完全相同的事情 — 从命令行到程序化访问的进阶之路。

## 概述

在上一个 mini project 中，你学会了用 AWS CLI 操作云资源。AWS CLI 是一个很棒的工具，但它是给**人**用的 — 你每次都要手动输入命令，看结果，再输入下一个命令。

现在想象一个场景：公司的安全团队要求你每天检查所有 IAM users，找出那些没有启用 MFA（多因素认证）的用户，然后把名单发给安全负责人。如果用 CLI，你得：先敲命令获取所有 users，然后手动复制结果到 Excel，再一个个检查 MFA 状态，最后手动写邮件... 这太累了，而且容易出错。

这就是为什么我们需要 **SDK**。

SDK 是 Software Development Kit（软件开发工具包）的缩写。简单说，SDK 是给**程序**用的工具，让你在代码里调用云服务的 API。有了 SDK，你可以写一个 Python 脚本：自动获取所有 users → 筛选没有 MFA 的 → 生成报告 → 发送邮件。整个流程自动化，每天定时运行，你就可以去喝咖啡了。

AWS 官方为每种主流编程语言都维护了一套 SDK。Python 的 SDK 叫做 **boto3**，它是一个可以用 `pip install boto3` 安装的 Python 库。本教程就是教你如何使用它。

## 学习目标

很多人学编程的方式是：遇到问题 → Google 搜索 → 复制粘贴代码 → 能跑就行。这种"头痛医头"的方式效率很低，因为下次遇到新问题，你又得从头搜索。

我推荐一种更高效的学习方式：

**第一步：先跑通一个简单的例子。** 不要试图一开始就理解所有东西。先把代码跑起来，看到结果，建立信心。我们这个 IAM 的例子就是这样一个简单的起点。

**第二步：回头理解核心概念。** 代码跑通后，停下来想想：为什么是这样写的？背后的结构是什么？对于 AWS，核心概念就是 service → action → parameter 这三层结构。

**第三步：学会找资料。** 知道去哪里找官方文档，比记住 100 个 API 更有用。因为 API 太多了，根本记不完，但找资料的方法是通用的。

为什么这样学效率高？因为 AWS 有 **430 多个 service**（EC2、S3、Lambda、DynamoDB...），每个 service 又有几十甚至上百个 action，加起来有 **30,000 多个 action**。这些 action 能做 30,000 多种不同的事情：创建服务器、存储文件、发送消息、训练 AI 模型、分析日志...

如果你一个个去学，学到老也学不完。但如果你掌握了 service → action → parameter 这个结构，你就有了一把万能钥匙。以后遇到任何需求，你只需要：确定是哪个 service → 在文档中找到对应的 action → 看看需要什么 parameter → 写代码调用。

完成这个练习后，你将具备以下能力：

1. 理解 SDK 的作用，知道什么时候该用 CLI、什么时候该用 SDK
2. 理解 boto3 的核心概念：Session（管理身份）和 Client（执行操作）
3. 掌握 CLI 命令到 boto3 调用的转换规则
4. 学会在官方文档中独立查找任何你需要的 API
5. 编写可以通过自动化测试验证的代码

## 前置条件

在开始之前，请确保你已经完成了上一个 mini project（Configure AWS CLI），并且你的 `~/.aws/credentials` 文件中已经配置了 named profile。你还需要具备基本的 Python 知识，比如知道什么是函数、字典和列表。如果这些概念你还不熟悉，建议先学习 Python 基础教程。

最后，确保你已经安装了项目依赖。在项目目录下运行 `mise run inst` 即可。

**关于 boto3 版本：** 打开 `pyproject.toml` 文件，你会看到 boto3 的依赖声明：

```toml
dependencies = [
    "boto3>=1.42.0,<2.0.0",
    ...
]
```

为什么用版本范围而不是固定版本？因为 boto3 更新**非常频繁** — 平均每天一次！你可以在 [PyPI boto3 发布历史](https://pypi.org/project/boto3/#history) 页面看到这一点。AWS 每次发布新功能或新服务，boto3 都会同步更新。使用版本范围可以让你自动获得新功能和 bug 修复，同时避免大版本升级带来的兼容性问题。

## 你将构建什么

这个练习的目标很明确：你需要在 `boto3_iam_basics.py` 文件中实现三个函数，每个函数都对应你在 CLI 教程中学过的一个命令：

| 你要实现的函数 | 对应的 AWS CLI 命令 |
|---|---|
| `list_iam_users()` | `aws iam list-users` |
| `get_iam_user()` | `aws iam get-user --user-name NAME` |
| `list_user_policies()` | `aws iam list-attached-user-policies --user-name NAME` |

完成后，运行 `mise run test`，如果所有测试都通过，说明你的实现是正确的。

---

## 核心概念

### boto3 本质上就是 Python 版的 AWS CLI

这是理解 boto3 最重要的一句话。boto3 和 AWS CLI 调用的是**同一套 AWS API**，只是表达方式不同：CLI 用命令行风格（单词之间用连字符连接），boto3 用 Python 风格（单词之间用下划线连接）。

更重要的是，它们遵循**完全相同的三层结构**：Service → Action → Parameter。

让我们对比一下 CLI 和 boto3 的写法：

```bash
# CLI 风格
aws iam list-users --max-items 10
#   ↑     ↑           ↑
# service action    parameter
```

```python
# boto3 风格
iam_client = session.client('iam')  # 选择 service
response = iam_client.list_users(MaxItems=10)  # 调用 action，传入 parameter
```

**转换规则很简单：**
- Service 名称保持不变：CLI 的 `iam` 就是 boto3 的 `'iam'`
- Action 的连字符变下划线：CLI 的 `list-users` 变成 boto3 的 `list_users()`
- Parameter 变成 PascalCase（每个单词首字母大写）：CLI 的 `--max-items` 变成 boto3 的 `MaxItems=`

一旦你记住这三条规则，你就可以把任何 CLI 命令"翻译"成 boto3 代码。

### Session：告诉 AWS "我是谁"

在使用 boto3 之前，你需要创建一个 `Session` 对象。Session 的作用是管理你的身份信息：你是谁（credentials）、你要连接哪个区域（region）。

```python
import boto3

# 方式 1：使用默认配置（会读取环境变量或 default profile）
session = boto3.Session()

# 方式 2：使用指定的 named profile（推荐！）
session = boto3.Session(profile_name='yourname_admin')

# 方式 3：同时指定 profile 和 region
session = boto3.Session(
    profile_name='yourname_admin',
    region_name='us-east-1'
)
```

还记得在 CLI 教程中，你配置了 named profile 吗？那个 profile 保存在 `~/.aws/credentials` 文件中。在 boto3 中，你通过 `profile_name` 参数告诉 Session 使用哪个 profile。

这和 CLI 的 `--profile` 参数是完全对应的：

```bash
# CLI 中使用 named profile
aws iam list-users --profile yourname_admin
```

```python
# boto3 中使用 named profile
session = boto3.Session(profile_name='yourname_admin')
```

### Client：执行具体的操作

Session 只是建立了身份，真正执行操作需要 Client。你从 Session 创建 Client，指定要使用哪个 service：

```python
# 创建 IAM service 的 client
iam_client = session.client('iam')

# 创建 S3 service 的 client
s3_client = session.client('s3')

# 创建 EC2 service 的 client
ec2_client = session.client('ec2')
```

有了 Client，你就可以调用这个 service 的各种 action 了：

```python
# 调用 IAM 的 list_users action
response = iam_client.list_users()
```

boto3 的返回值是 Python 字典，结构和 CLI 的 JSON 输出完全相同。你需要从字典中提取你需要的部分：

```python
response = iam_client.list_users()
# response 的结构大概是这样：
# {
#     'Users': [
#         {'UserName': 'alice', 'UserId': '...', 'Arn': '...'},
#         {'UserName': 'bob', 'UserId': '...', 'Arn': '...'},
#     ],
#     'IsTruncated': False,
#     ...
# }

# 提取你需要的 Users 列表
users = response['Users']
```

### 如何查找 boto3 文档

自己找资料的能力非常重要。与其记住每个 API 的用法，不如记住在哪里能找到它们。

boto3 的官方文档地址是：https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/index.html

这个页面列出了 AWS 的所有 service。左侧有一个搜索框，你可以直接搜索 service 名称（比如 "iam"、"s3"、"ec2"）。

当你进入某个 service 的页面（比如 IAM），你会看到这个 service 支持的所有方法（也就是 action）。点击某个方法，你会看到：

1. **Request Syntax** — 告诉你如何调用这个方法
2. **Parameters** — 告诉你有哪些参数可以传
3. **Response Syntax** — 告诉你返回值的结构是什么样的
4. **Examples** — 有时候会有示例代码

举个例子，如果你想知道 `list_users()` 方法怎么用，可以访问：
https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/iam/client/list_users.html

这个页面会告诉你所有你需要知道的信息。

---

## 练习

### 练习 1：熟悉项目结构

在动手写代码之前，先花几分钟了解一下项目的文件结构。

打开 `learn_aws_cli_and_api_basic/boto3_iam_basics.py` 文件。你会看到三个函数的"骨架"，每个函数里面都有详细的注释告诉你要做什么。你的任务就是把这些函数实现出来。

然后打开 `tests/test_boto3_iam_basics.py` 文件。这是测试文件，用来验证你的实现是否正确。

**重要：** 在测试文件的顶部，你会看到两个需要配置的变量：

```python
YOUR_IAM_USER_NAME = "your_user_name_here"  # <-- Change this!
AWS_PROFILE = None  # <-- Change this if using named profile!
```

你需要：
1. 把 `YOUR_IAM_USER_NAME` 改成你自己的 IAM user 名称（就是你在 CLI 教程中使用的那个）
2. 如果你使用 named profile（在 CLI 教程中删除了 default profile），把 `AWS_PROFILE` 改成你的 profile 名称，比如 `AWS_PROFILE = "yourname_admin"`

如果你不改这些值，部分测试会被跳过或失败。

### 练习 2：实现 list_iam_users 函数

现在开始写代码。打开 `boto3_iam_basics.py`，找到 `list_iam_users` 函数。

这个函数的目标是复现 `aws iam list-users` 命令。根据注释中的提示，你需要：

1. 从传入的 Session 创建一个 IAM client
2. 调用 client 的 `list_users()` 方法
3. 从返回的字典中提取 `'Users'` 列表并返回

完整的实现代码应该是这样的：

```python
def list_iam_users(boto_ses: boto3.Session) -> list:
    client = boto_ses.client('iam')
    response = client.list_users()
    return response['Users']
```

就这么简单，三行代码。写完后，运行测试验证一下：

```bash
pytest tests/test_boto3_iam_basics.py::TestListIamUsers -v
```

如果你还没有修改 `YOUR_IAM_USER_NAME`，有一个测试会被跳过，这是正常的。

### 练习 3：实现 get_iam_user 函数

这个函数对应 `aws iam get-user --user-name NAME` 命令。注意 CLI 的 `--user-name` 参数在 boto3 中变成了 `UserName`（PascalCase）。

```python
def get_iam_user(boto_ses: boto3.Session, user_name: str) -> dict:
    client = boto_ses.client('iam')
    response = client.get_user(UserName=user_name)
    return response['User']
```

注意返回的是 `response['User']`（单数），而不是 `response['Users']`（复数）。因为这个 API 只返回一个 user 的信息。

### 练习 4：实现 list_user_policies 函数

这个函数对应 `aws iam list-attached-user-policies --user-name NAME` 命令。

注意 CLI 的 action 名称 `list-attached-user-policies` 在 boto3 中变成了 `list_attached_user_policies`（连字符变下划线）。

```python
def list_user_policies(boto_ses: boto3.Session, user_name: str) -> list:
    client = boto_ses.client('iam')
    response = client.list_attached_user_policies(UserName=user_name)
    return response['AttachedPolicies']
```

### 练习 5：运行完整测试

三个函数都实现后，是时候运行完整的测试了。

首先，确保你已经修改了 `tests/test_boto3_iam_basics.py` 中的两个变量：
- `YOUR_IAM_USER_NAME` — 你的 IAM user 名称
- `AWS_PROFILE` — 你的 named profile 名称（如果你删除了 default profile）

然后运行测试：

```bash
mise run test
```

如果一切顺利，你应该看到类似这样的输出：

```
tests/test_boto3_iam_basics.py::TestListIamUsers::test_returns_list PASSED
tests/test_boto3_iam_basics.py::TestListIamUsers::test_list_not_empty PASSED
tests/test_boto3_iam_basics.py::TestListIamUsers::test_your_user_exists PASSED
tests/test_boto3_iam_basics.py::TestGetIamUser::test_returns_dict PASSED
tests/test_boto3_iam_basics.py::TestGetIamUser::test_user_has_correct_name PASSED
tests/test_boto3_iam_basics.py::TestListUserPolicies::test_returns_list PASSED
tests/test_boto3_iam_basics.py::TestListUserPolicies::test_admin_has_policies PASSED
```

恭喜！你已经成功用 boto3 复现了 CLI 教程中的所有操作。

### 练习 6：独立查找文档

这个练习的目标是让你练习独立查找文档的能力。

**任务：** 找出如何用 boto3 列出所有 S3 buckets。

**提示：**
1. 打开 boto3 文档首页：https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/index.html
2. 在左侧搜索框搜索 "s3"
3. 进入 S3 service 页面，找到 `list_buckets` 方法

找到后，在 Python REPL 中验证一下：

```python
>>> import boto3
>>> session = boto3.Session(profile_name='yourname_admin')
>>> s3_client = session.client('s3')
>>> response = s3_client.list_buckets()
>>> print(response['Buckets'])
```

这个练习的意义在于：找 S3 的方法和找 IAM 的方法是**完全一样的流程**。一旦你学会了这个流程，你就能找到 AWS 430 多个 service 中任何一个的任何 API。

---

## 反思：我们学到了什么？

让我们回顾一下这个教程的核心内容：

**关于 SDK：** CLI 是给人用的，SDK 是给程序用的。当你需要自动化、需要把多个 API 调用串联起来、需要在代码中处理 AWS 操作时，SDK 是必需的工具。

**关于 boto3：** boto3 本质上就是 Python 版的 AWS CLI。它们调用同一套 API，只是语法风格不同。CLI 的连字符在 boto3 中变成下划线，参数名变成 PascalCase。

**关于 Session 和 Client：** Session 管理你的身份（谁在调用、连接哪个区域），Client 执行具体的操作。创建 Session 时用 `profile_name` 指定使用哪套 credentials。

**关于查找文档：** 知道去哪里找资料，比记住所有 API 更重要。官方文档是最权威的来源。

最重要的收获是：**掌握了 service → action → parameter 的结构，你就掌握了打开 AWS 30,000 多个 API 的钥匙。** 以后遇到任何 AWS 需求，你的思路应该是：

1. 这是哪个 service 的事？
2. 我需要哪个 action？（在文档中搜索）
3. 这个 action 需要什么 parameter？返回什么？
4. 写代码调用

这就是"授人以渔"的学习方式。

---

## 导师寄语

我见过很多人学 boto3 的方式是：遇到需求 → Google 搜索 → 复制粘贴一段代码 → 能跑就行。这种方式的问题在于，你永远处于"被动"状态 —— 每次遇到新需求，都得从头搜索，而且搜到的代码不一定适合你的场景。

我希望通过这个教程，你能建立一种"主动"的学习方式：理解底层结构，知道去哪里找资料，然后自己组装解决方案。

有了这个基础，学习任何新的 AWS 操作都会非常快。你不是在"学 30,000 个 API"，而是在"用同一个框架理解 30,000 个 API"。

几个实用的建议：

**先 CLI 后 SDK。** 如果你对某个 AWS 操作不熟悉，先在 CLI 里试一试。CLI 的反馈更直接，调试更方便。等你确定 CLI 命令能工作了，再"翻译"成 boto3 代码。

**善用 Python REPL。** 不确定某个 API 返回什么？打开 Python，import boto3，直接调用看看。比看文档更直观。

**把 Session 作为参数传入函数。** 这叫"依赖注入"，让你的代码更灵活、更容易测试。这是一个好的编程习惯。

下一步，试试其他 service：

```python
# EC2 - 列出所有 instances
ec2 = session.client('ec2')
ec2.describe_instances()

# Lambda - 列出所有 functions
lambda_client = session.client('lambda')
lambda_client.list_functions()
```

同样的模式，不同的 service。这就是理解结构的力量。

---

## 快速参考

**创建 Session 和 Client：**
```python
import boto3

session = boto3.Session(profile_name='yourname_admin')
iam = session.client('iam')
s3 = session.client('s3')
ec2 = session.client('ec2')
```

**CLI 到 boto3 的转换：**
```
aws iam list-users                  →  iam.list_users()
aws iam get-user --user-name alice  →  iam.get_user(UserName='alice')
aws iam list-attached-user-policies →  iam.list_attached_user_policies(...)
```

**文档链接：**
- [boto3 所有 Service 索引](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/index.html)
- [IAM Client 文档](https://boto3.amazonaws.com/v1/documentation/api/latest/reference/services/iam.html)

**项目文件：**
- `learn_aws_cli_and_api_basic/boto3_iam_basics.py` — 你要实现的代码
- `tests/test_boto3_iam_basics.py` — 测试文件（记得改 `YOUR_IAM_USER_NAME`）

---

## 参考实现

这个练习的成功通过以下方式衡量：

1. `mise run test` 所有测试通过
2. 你能解释 CLI 命令如何转换成 boto3 调用
3. 你能在 boto3 文档中独立找到任何你需要的 API
