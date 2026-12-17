// Step 6 + Step 7：结构化输出（Order 结构体 -> JSON Schema）+ 零成本本地单测
// 注：anthropic 处于 0.2.0 公测阶段，若升级版本请对照 docs.rs/anthropic 确认输出配置与解析方法名。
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
        // 验证发给 API 的 output_config 中确实带上了字段文档注释作为 description
        assert_eq!(
            api.last_request().json()["output_config"]["format"]["schema"]["properties"]["price"]["description"],
            "Unit price in dollars"
        );
        Ok(())
    }
}
