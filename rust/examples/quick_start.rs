use crawlora_pinedrama::{Client, ModelPinedramaBrowseResponseDoc, PinedramaBrowseParams};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let api_key = std::env::var("CRAWLORA_API_KEY")?;
    let client = Client::new(api_key)?;
    let response = client
        .pinedrama
        .browse(PinedramaBrowseParams {
            count: Some(3),
            ..Default::default()
        })
        .await?;
    let data: ModelPinedramaBrowseResponseDoc = response.into_json()?;
    println!("{data:#?}");
    Ok(())
}
