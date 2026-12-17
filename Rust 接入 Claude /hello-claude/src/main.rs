// Step 5 + Step 7：流式问答 CLI + 零成本 MockHttpClient 本地单元测试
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
