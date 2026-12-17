// Step 3：最小可编译示例（对应 README 入门代码 + 补齐 tokio 双特性）
use anthropic::{
    Client,
    types::messages::{MessageCreateParams, MessageParam, Model},
};

#[tokio::main]
async fn main() -> anthropic::Result<()> {
    let client = Client::from_env()?; // 自动读取环境变量 ANTHROPIC_API_KEY

    let params = MessageCreateParams::new(
        Model::ClaudeOpus5_5,
        [MessageParam::user("Hello, Claude")],
        1024,
    );
    let message = client.messages().create(params).await?;
    println!("{}", message.text());
    Ok(())
}
