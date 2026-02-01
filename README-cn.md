# 配置 AWS CLI

> 学习配置 AWS CLI 并理解 service/action/parameter 结构 — 这是你用代码管理云资源的第一步。

## 概述

云服务为你提供强大的计算资源：运行程序的服务器、存储数据的硬盘、比家用网络快上千倍的网络线缆。但你如何控制这些资源？通过 API — 管理你虚拟基础设施的那双"手"。

这个 mini project 聚焦于 AWS CLI（Command Line Interface，命令行界面），这是与 AWS 交互最通用、最与编程语言无关的方式。我们先学这个，因为 CLI 技能可以迁移到任何环境、任何编程语言、任何自动化工具。

## 学习目标

在深入云计算之前，你需要一种可靠的方式与云服务通信。就像学开车一样 — 在你能去任何有趣的地方之前，你需要知道如何操作控制器。AWS CLI 就是你在云端的方向盘。

完成这个练习后，你将能够：

1. 理解什么是 API 以及为什么它对云计算很重要
2. 用你的 credentials 配置 AWS CLI
3. 执行基本的 IAM 命令来验证你的配置
4. 浏览 AWS CLI 文档来找到任何你需要的命令
5. 理解 service/action/parameter 层级结构 — 使用任何 AWS 命令的关键
6. 使用 named profiles 安全地管理多个 AWS 账户

## 前置条件

- 拥有 Admin Policy 的 AWS IAM User（在之前的课程中创建）
- Access Key ID 和 Secret Access Key 存储在 LastPass 中
- 基本的终端/命令行熟悉度
- 已安装 mise（来自之前的课程）

## 你将构建什么

完成这个练习后，你将拥有：

- 一个正确配置的 `~/.aws/credentials` 文件，使用 named profile
- 一个正确配置的 `~/.aws/config` 文件，设置了你偏好的 region
- 能够运行 AWS CLI 命令并为任何 AWS 服务找到文档

---

## 核心概念

### 什么是 API？

当你使用云服务时，你实际上是在租用基础设施：运行程序的电脑、存储数据的硬盘、比家用网络快得多的网络连接。

但你如何实际控制这些资源？你不能物理接触 AWS 的服务器 — 它们在世界各地的数据中心里。这就是 API 的用武之地。

**API（Application Programming Interface，应用程序编程接口）** 是让你管理云资源的那双"手"。就像你用手操作物理电脑一样 — 按键、点击鼠标、插入线缆 — API 让你通过代码和命令操作云资源。

当你运行一个 AWS CLI 命令时，你就是在发起一个 API 调用。这个命令通过互联网传输到 AWS 服务器，用你的 credentials 进行身份验证，执行你的请求，然后返回结果。

### 什么是 AWS CLI？

有几种方式可以与 AWS API 交互：

- **AWS Console** — Web 界面，点击按钮（适合探索，不适合自动化）
- **AWS CLI** — 命令行工具（我们今天学的）
- **AWS SDKs** — 编程语言的库，如 Python（boto3）、JavaScript 等

为什么从 CLI 开始？

1. **通用** — 在任何操作系统上工作方式相同
2. **语言无关** — 不需要编程语言
3. **可脚本化** — 容易用 shell scripts 自动化
4. **可迁移** — CLI 概念适用于任何云提供商

我们先专注于 CLI。当你需要从应用程序中程序化访问时，再学 SDK。

### 三层结构：Service / Action / Parameter

这是本课最重要的概念。每个 AWS CLI 命令都遵循这个结构：

```
aws <service> <action> [--parameter value]
```

- **Service** — 你要与哪个 AWS 服务对话（iam, s3, ec2, lambda 等）
- **Action** — 你想执行什么操作（list-users, create-bucket 等）
- **Parameter** — 自定义操作的额外选项（--user-name, --region 等）

示例分解：

```bash
aws iam list-users --max-items 10
```

- Service: `iam`（Identity and Access Management，身份和访问管理）
- Action: `list-users`（获取 IAM users 列表）
- Parameter: `--max-items 10`（限制结果为 10 条）

一旦你理解了这个层级结构，你就能搞清楚任何 AWS CLI 命令。你不需要背命令 — 你需要知道如何找到它们。

### Profiles：管理多个 AWS 账户

在实际工作中，你经常需要处理多个 AWS 账户：

- 用于学习的个人账户
- 公司开发账户
- 公司生产账户
- 客户账户

**Profiles** 让你在不同的 credentials 集之间切换。如果没有 profiles，你可能会意外地在错误的账户上运行命令 — 想象一下，当你以为在清理测试环境时，却删除了生产数据。

**强烈建议：** 始终使用 named profiles 而不是 `default`。这强制你明确指定你正在使用哪个账户，防止代价高昂的错误。

---

## 练习

### 练习 1：通过 mise 安装 AWS CLI

**目标：** 确保 AWS CLI 已安装并可以使用。

**操作步骤：**

1. 打开这个项目中的 `mise.toml` 文件，注意 `aws = "latest"` 这一行 — 这意味着 AWS CLI 已经配置为项目工具
2. 如果这是你第一次 clone 这个 repo，运行：
   ```bash
   mise install
   ```
3. 验证安装：
   ```bash
   aws --version
   ```

**你会注意到：**

你应该看到类似 `aws-cli/2.x.x Python/3.x.x ...` 的输出。具体版本号不重要 — 重要的是命令能成功运行。

> **关键洞察：** mise 按项目管理工具版本。当你进入这个目录时，mise 会自动激活正确的 AWS CLI 版本。

---

### 练习 2：配置 AWS Credentials

**目标：** 设置你的 AWS credentials 和 config 文件。

**理解 Home Directory：**

在开始之前，让我们弄清楚这些文件在哪里：

- `~`（波浪号）是一个快捷方式，意思是"我的 home directory"
- `$HOME` 是指向同一位置的环境变量
- 在 Mac/Linux 上：通常是 `/Users/yourname` 或 `/home/yourname`
- 在 GitHub Codespace 中：`/home/codespace`

所以 `~/.aws/config` 的意思是"在我的 home directory 里面的 `.aws` 文件夹里面的一个叫 `config` 的文件。"

**操作步骤：**

1. 从 LastPass 获取你的 Access Key ID 和 Secret Access Key

2. 阅读官方文档以理解我们要配置什么：
   - [CLI Configuration Basics](https://docs.aws.amazon.com/cli/v1/userguide/cli-chap-configure.html)
   - [Configuration Files](https://docs.aws.amazon.com/cli/v1/userguide/cli-configure-files.html)

3. 如果 `.aws` 目录不存在，创建它：
   ```bash
   mkdir -p ~/.aws
   ```

4. 创建并编辑 `~/.aws/config`。这里有几种方式：

   **选项 A：使用 nano（对初学者最简单）**
   ```bash
   nano ~/.aws/config
   ```
   输入下面的内容，然后按 `Ctrl+O` 保存，`Ctrl+X` 退出。

   **选项 B：使用 VS Code（在 GitHub Codespace 或本地）**
   ```bash
   code ~/.aws/config
   ```
   这会在 VS Code 中打开文件，你可以正常编辑和保存。

   **选项 C：使用 vim**
   ```bash
   vim ~/.aws/config
   ```
   按 `i` 进入插入模式，输入内容，按 `Esc`，然后输入 `:wq` 保存并退出。

   **`~/.aws/config` 的内容：**
   ```
   [default]
   region = us-east-1
   output = json
   ```

5. 用同样的方法创建并编辑 `~/.aws/credentials`：
   ```bash
   nano ~/.aws/credentials
   ```

   **`~/.aws/credentials` 的内容：**
   ```
   [default]
   aws_access_key_id = YOUR_ACCESS_KEY_HERE
   aws_secret_access_key = YOUR_SECRET_KEY_HERE
   ```
   用你从 LastPass 获取的实际 keys 替换 `YOUR_ACCESS_KEY_HERE` 和 `YOUR_SECRET_KEY_HERE`。

6. 验证你的配置是否工作：
   ```bash
   aws iam list-users
   ```

**你会注意到：**

你应该看到一个 JSON 响应，列出你账户中的 IAM users。你至少会看到一个 user — 你在之前课程中创建的那个。

> **关键洞察：** AWS CLI 将 credentials 和 configuration 分开存储。`credentials` 保存敏感的 keys（永远不要提交到 git！），`config` 保存 region 和 output format 等偏好设置。`.aws` 文件夹以点开头，使它成为一个"隐藏"文件夹 — 使用 `ls -la ~` 来查看它。

---

### 练习 3：探索 IAM 命令

**目标：** 练习使用 AWS CLI 并理解输出。

**操作步骤：**

1. 列出你账户中的所有 IAM users：
   ```bash
   aws iam list-users
   ```

2. 获取特定 user 的详细信息（用列表中的实际 username 替换 `YOUR_USERNAME`）：
   ```bash
   aws iam get-user --user-name YOUR_USERNAME
   ```

**你会注意到：**

`list-users` 命令返回一个包含基本信息的 users 数组。`get-user` 命令返回单个 user 的详细信息，包括创建日期和 ARN（Amazon Resource Name）。

> **关键洞察：** 大多数 AWS 服务都遵循 `list-*` / `get-*` / `create-*` / `delete-*` 模式。一旦你学会这个模式，你就能猜到任何服务的命令。

---

### 练习 4：学会查找文档

**目标：** 培养自己找到任何 AWS CLI 命令的能力。

这比背命令更重要。知道如何找信息比信息本身更有价值。

**操作步骤：**

1. 收藏 AWS CLI 主文档：
   - [AWS CLI User Guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html)

2. 收藏命令参考索引（所有服务）：
   - [AWS CLI Command Reference](https://docs.aws.amazon.com/cli/latest/reference/)

3. 探索 IAM 服务参考：
   - [IAM Commands](https://docs.aws.amazon.com/cli/latest/reference/iam/)

4. 查看特定命令的文档：
   - [list-users Command](https://docs.aws.amazon.com/cli/latest/reference/iam/list-users.html)

**你会注意到：**

每个命令页面显示：
- 它做什么的描述
- Synopsis（如何调用它）
- Options（所有可用的 parameters）
- Examples
- Output 结构

> **关键洞察：** 你不需要背命令。你需要知道在哪里找。想要快速答案，问 AI："我想用 AWS CLI 做 [某事]。我需要什么 service、action 和 parameters？"

---

### 练习 5：练习查找命令（挑战）

**目标：** 应用你的文档技能解决实际问题。

在之前的课程中，你给你的 IAM user 附加了一个 policy。现在弄清楚：

**挑战：** 你会用什么 AWS CLI 命令来查看哪些 policies 附加到了你的 IAM user？

**提示：**
- 想想三层结构：service / action / parameter
- Service 是 `iam`
- 什么 action 会列出 user 的 policies？
- 什么 parameter 会指定哪个 user？

**如何处理这个问题：**

1. 搜索 IAM 命令参考，或者
2. 问 AI："我想用 AWS CLI 列出附加到 IAM user 的 policies。我需要什么命令？"

**不要直接找答案。** 目标是练习自己找到它。当你找到后，运行命令来验证它是否工作。

> **关键洞察：** 这就是真正的云工程师的工作方式。他们不背每个命令 — 他们知道如何快速找到需要的东西。

---

### 练习 6：切换到 Named Profile

**目标：** 配置一个 named profile 并理解为什么这很重要。

**操作步骤：**

1. 在文档中阅读关于 profiles 的内容：
   - [Named Profiles](https://docs.aws.amazon.com/cli/v1/userguide/cli-configure-files.html#cli-configure-files-format-profile)

2. 编辑 `~/.aws/config` 使用 named profile（用你的实际名字替换 `yourname`）：
   ```
   [profile yourname_admin]
   region = us-east-1
   output = json
   ```

3. 类似地编辑 `~/.aws/credentials`：
   ```
   [yourname_admin]
   aws_access_key_id = YOUR_ACCESS_KEY_HERE
   aws_secret_access_key = YOUR_SECRET_KEY_HERE
   ```

4. 删除或注释掉两个文件中的 `[default]` 部分

5. 测试你的 named profile：
   ```bash
   aws iam list-users --profile yourname_admin
   ```

**你会注意到：**

没有 `--profile` 标志，命令会失败，因为没有 default profile。这是故意的 — 它强制你明确指定你正在使用哪个账户。

> **关键洞察：** Named profiles 防止事故。在专业环境中，意外地在错误的账户上运行命令可能造成严重损害。始终明确指定。

---

## 反思：我们学到了什么？

在这个练习中，我们涵盖了：

- **API 作为云资源的接口** — 控制你无法物理接触的基础设施的程序化方式

- **AWS CLI 作为通用工具** — 语言无关、可脚本化、可跨环境迁移

- **三层结构** — 每个命令都是 `aws <service> <action> [--parameters]`

- **文档技能** — 知道在哪里找信息比背命令更有价值

- **Named profiles 保证安全** — 明确指定账户防止代价高昂的错误

最重要的收获：**你不需要背 AWS 命令。** 你需要理解 service/action/parameter 结构并知道如何找文档。有了这两个技能，你能在几分钟内搞清楚任何 AWS 操作。

---

## 导师寄语

**为什么这个练习很重要：**

我见过很多学习者试图背 AWS 命令，或者完全依赖从教程复制粘贴。这两种方法在实际情况中都会失败。命令会变化，教程会过时，你会面对没有教程涵盖的独特问题。

区分高效云工程师和挣扎的工程师的，不是他们背了多少命令 — 而是他们快速找到并应用信息的能力。三层心智模型（service/action/parameter）给你一个框架来理解任何 AWS 命令，甚至是你从未见过的。

**关键洞察：**

- 在 SDK 之前先学 CLI。概念直接迁移，而且 CLI 更容易实验
- Named profiles 不仅仅是最佳实践 — 它们是防止可能让你公司损失数千美元错误的必要保护
- 当你卡住时，你的第一反应应该是"我在哪里能找到这个？"而不是"命令是什么？"一旦你回答了第一个问题，第二个问题就变简单了

**下一步：**

一旦你熟悉了基本的 IAM 命令，尝试探索其他服务：
- `aws s3 ls` — 列出 S3 buckets
- `aws ec2 describe-instances` — 列出 EC2 instances

同样的模式，不同的服务。这就是理解结构的力量。

---

## 快速参考

**配置文件：**
- `~/.aws/config` — Region、output format、profile 设置
- `~/.aws/credentials` — Access keys（保密！）

**基本命令：**
```bash
aws --version                              # 检查 CLI 版本
aws iam list-users                         # 列出 IAM users
aws iam get-user --user-name NAME          # 获取 user 详情
aws iam list-users --profile PROFILE_NAME  # 使用特定 profile
```

**文档链接：**
- [AWS CLI User Guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-welcome.html)
- [Command Reference (all services)](https://docs.aws.amazon.com/cli/latest/reference/)
- [IAM Commands](https://docs.aws.amazon.com/cli/latest/reference/iam/)

**这个项目中的关键文件：**
- `mise.toml` — 将 AWS CLI 定义为项目工具

---

## 参考实现

这个练习专注于配置而不是代码。你的成功通过以下方式衡量：

1. 成功运行 `aws iam list-users --profile yourname_admin`
2. 你的 credentials 文件中没有 `[default]` 部分
3. 能够解释 service/action/parameter 结构
