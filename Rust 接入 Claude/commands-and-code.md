# Rust 接入 Claude 官方 SDK（anthropic 0.2.0）命令与完整示例代码

配套视频：`rust-sdk-claude-zh-2160p.mp4`
适用环境：Rust `1.94.1+`（视频演示环境 `1.100.1`）、系统 C 编译器、官方 `anthropic` crate `0.2.0`（Public Beta）

---

## 一、环境准备与安装 Rust（第 1–2 步）

### 1. 安装 C 编译器（若本机尚未安装）
```bash
# macOS
xcode-select --install

# Ubuntu / Debian
sudo apt update && sudo apt install -y build-essential
```

### 2. 安装 Rust 与 Cargo（rustup）
```bash
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh
```

### 3. 当前终端立即加载环境变量并核对版本
```bash
# 避免在同一窗口遇到 cargo: command not found
. "$HOME/.cargo/env"

cargo --version
rustc --version
```
> 要求 `1.94.1` 或更高版本；同时注意 **`anthropic <= 0.0.9`** 是旧社区库，务必确认安装 **`>= 0.1.0`**（当前推荐 `0.2.0`）。

---

## 二、项目一：`hello-claude`（基础调用 → 避坑一 → 流式问答 → Mock 单测）

### 1. 创建项目并添加依赖（含避坑一修复）
```bash
cargo new hello-claude
cd hello-claude

# 官方 README 仅写了这一行（直接编译会报 E0433 找不到 tokio / E0752 async main）
cargo add anthropic

# 避坑一：必须添加 tokio 并开启 macros 和 rt-multi-thread 两个特性
# 注意：只运行 `cargo add tokio` 同样会因缺少 #[tokio::main] 宏而失败
cargo add tokio --features macros,rt-multi-thread

# 编译验证
cargo build
```

### 2. 配置 API Key 并运行测试（第 4 步）
```bash
# 未设置 Key 运行，会提示缺少 ANTHROPIC_API_KEY
cargo run

# 在当前终端导出 Claude Console 创建的 API Key
export ANTHROPIC_API_KEY="sk-ant-你的真实密钥"

# 再次运行（真实调用按 Token 计费，测试提示词尽量简短）
cargo run
```
> 若返回 `401 invalid x-api-key`，说明密钥复制或粘贴有误。

### 3. 最小入门示例代码（第 3 步 `src/main.rs`）
```rust
use anthropic::{
    Client,
    types::messages::{MessageCreateParams, MessageParam, Model},
};

#[tokio::main]
async fn main() -> anthropic::Result<()> {
    let client = Client::from_env()?; // 自动读取 ANTHROPIC_API_KEY

    let params = MessageCreateParams::new(
        Model::ClaudeOpus5_5,
        [MessageParam::user("Hello, Claude")],
        1024,
    );
    let message = client.messages().create(params).await?;
    println!("{}", message.text());
    Ok(())
}
```

### 4. 开启零成本测试特性（第 7 步）
```bash
# 忘记添加 --features test-util 会报 unresolved import `anthropic::transport::mock`
cargo add anthropic --dev --features test-util
```

### 5. 完整流式问答 CLI + 本地 Mock 单元测试（第 5 步 + 第 7 步 `src/main.rs`）
```rust
use anthropic::Client;
use anthropic::types::messages::{MessageCreateParams, MessageParam};

#[tokio::main]
async fn main() -> anthropic::Result<()> {
    let question: String = std::env::args().skip(1).collect::<Vec<_>>().join(" ");
    if question.is_empty() {
        eprintln!("usage: cargo run -- \"your question\"");
        return Ok(());
    }
    let client = Client::from_env()?;
    ask(&client, &question).await?;
    Ok(())
}

async fn ask(client: &Client, question: &str) -> anthropic::Result<String> {
    let params = MessageCreateParams::new(
        "claude-opus-5-5",
        [MessageParam::user(question)],
        1024,
    );
    let mut stream = client.messages().create_stream(params).accumulate().await?;
    while let Some(event) = stream.try_next().await? {
        if let Some(text) = event.text_delta() {
            print!("{text}");
        }
    }
    let message = stream.final_message().await?;
    println!("\n{} output tokens", message.usage.output_tokens);
    Ok(message.text())
}

#[cfg(test)]
mod tests {
    use super::ask;
    use anthropic::transport::mock::MockHttpClient;
    use anthropic::types::messages::Message;

    #[tokio::test]
    async fn streams_without_a_key() -> anthropic::Result<()> {
        let api = MockHttpClient::new();
        api.push_message_stream(Message::mock("Ferris is the Rust crab."));

        let answer = ask(&api.client(), "Who is Ferris?").await?;
        assert_eq!(answer, "Ferris is the Rust crab.");
        assert_eq!(
            api.last_request().json()["messages"][0]["content"],
            "Who is Ferris?"
        );
        Ok(())
    }
}
```

### 6. 运行命令行与零费用单测
```bash
# 空参数只输出用法提示，不调用接口
cargo run

# 传入问题流式输出回答并打印输出 Token 数量
cargo run -- "Explain Rust ownership in one paragraph"

# 零密钥、零网络、0.00s 本地单元测试
cargo test -- --nocapture
```

---

## 三、项目二：`extract`（结构化输出 + 避坑二 + Mock 单测，第 6–7 步）

### 1. 创建项目并补齐所有必需依赖（含避坑二修复）
```bash
cd ..
cargo new extract
cd extract

# 文档提到的 SDK 特性与异步运行时
cargo add anthropic --features schemars
cargo add tokio --features macros,rt-multi-thread

# 避坑二：因为结构体直接用到了 serde::Deserialize 与 schemars::JsonSchema，
# 项目本身也必须显式安装这两个 crate，否则会报 E0433 / E0277
cargo add serde --features derive
cargo add schemars

# 如需同时做离线单测
cargo add anthropic --dev --features schemars,test-util

cargo build
```

### 2. `extract/src/main.rs` 示例代码
> 说明：`anthropic` 处于 `0.2.0` Public Beta 阶段，下方第 1–19 行与视频画面完全一致；`extract()` 中的结构化输出配置方法随小版本演进可能微调，若升级版本请对照 [docs.rs/anthropic](https://docs.rs/anthropic) 核对。

```rust
use anthropic::Client;
use anthropic::types::messages::{JsonOutputFormat, MessageCreateParams, MessageParam, OutputConfig};

#[derive(Debug, PartialEq, serde::Deserialize, schemars::JsonSchema)]
struct Order {
    product: String,
    /// Unit price in dollars
    price: f64,
}

#[tokio::main]
async fn main() -> anthropic::Result<()> {
    let client = Client::from_env()?;
    let order = extract(&client, "Extract the order: one notebook for $4.50").await?;
    println!("{}: ${}", order.product, order.price);
    Ok(())
}

async fn extract(client: &Client, text: &str) -> anthropic::Result<Order> {
    let params = MessageCreateParams::new(
        "claude-opus-5-5",
        [MessageParam::user(text)],
        1024,
    )
    .output_config(OutputConfig::new().format(JsonOutputFormat::for_type::<Order>()));

    let message = client.messages().create(params).await?;
    let order: Order = serde_json::from_str(&message.text())
        .expect("Claude structured output should match Order schema");
    Ok(order)
}

#[cfg(test)]
mod tests {
    use super::{Order, extract};
    use anthropic::transport::mock::MockHttpClient;
    use anthropic::types::messages::Message;

    #[tokio::test]
    async fn parses_an_order() -> anthropic::Result<()> {
        let api = MockHttpClient::new();
        api.push_message(Message::mock(r#"{"product":"notebook","price":4.5}"#));

        let order = extract(&api.client(), "Extract the order: one notebook for $4.50").await?;
        assert_eq!(
            order,
            Order {
                product: "notebook".to_string(),
                price: 4.5,
            }
        );
        Ok(())
    }
}
```

### 3. 实际发往 API 的 `output_config` JSON Schema（Rust 文档注释会自动映射为 `description`）
```json
{
  "format": {
    "type": "json_schema",
    "schema": {
      "type": "object",
      "properties": {
        "product": {
          "type": "string"
        },
        "price": {
          "type": "number",
          "description": "Unit price in dollars"
        }
      },
      "required": [
        "product",
        "price"
      ],
      "title": "Order",
      "additionalProperties": false
    }
  }
}
```

### 4. 运行 `extract` 离线测试
```bash
cargo test
```

---

## 四、公测阶段版本锁定建议（第 8 步 `Cargo.toml`）

```toml
[dependencies]
# 建议显式锁定版本，升级前先阅读 GitHub 仓库里的 CHANGELOG.md
anthropic = "=0.2.0"
tokio = { version = "1.54.2", features = ["macros", "rt-multi-thread"] }
```

---

## 五、官方参考链接
- GitHub 仓库：https://github.com/anthropics/anthropic-sdk-rust
- Docs.rs 文档：https://docs.rs/anthropic
- Claude 开发者平台：https://platform.claude.com
- Claude Console（创建 API Key）：https://console.anthropic.com
