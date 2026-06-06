import asyncio
import argparse
import os
import json
import pandas as pd
from pydantic import BaseModel, Field
from typing import Optional
from crawl4ai import AsyncWebCrawler, BrowserConfig, CrawlerRunConfig, CacheMode
from crawl4ai.extraction_strategy import LLMExtractionStrategy

# 1. Dynamic Data Structure using Pydantic
class GenericBusinessDetail(BaseModel):
    name: str = Field(description="The clean official name of the business, entity, or factory")
    address: Optional[str] = Field(default="", description="Complete postal, plot, or geographic address")
    email: Optional[str] = Field(default="", description="Official corporate or contact Email address")
    business_type: Optional[str] = Field(default="", description="Category type like Manufacturer, Supplier, Store, etc.")
    phone_contact: Optional[str] = Field(default="", description="All visible phone numbers, mobile numbers, or contact names")

async def scrape_any_page(target_url: str, content_type: str, output_name: str):
    """
    Scrapes any user-provided URL dynamically using Crawl4AI and LLM Strategy.
    Outputs a clean CSV with NO trailing source URLs or links.
    """
    print(os.linesep + "="*60)
    print(f"🚀 Initializing AI Scraper Component...")
    print(f"🔗 Target URL: {target_url}")
    print(f"🎯 Target Context/Data Type: {content_type}")
    print("="*60 + os.linesep)

    # Configure robust, automated desktop browser simulation
    browser_config = BrowserConfig(
        headless=True,
        extra_args=["--disable-blink-features=AutomationControlled", "--no-sandbox"]
    )
    
    # Instructing the AI dynamically based on user's desired data context
    extraction_strategy = LLMExtractionStrategy(
        provider="openai/gpt-4o-mini",  # Standard accessible smart parsing LLM
        response_format=GenericBusinessDetail,
        instruction=f"Analyze the page content carefully. Extract entities related to '{content_type}'. "
                    f"Identify their precise names, addresses, emails, type, and contact numbers. "
                    f"Do NOT capture any raw hyperlinked URLs or anchor tags.",
        verbose=False
    )
    
    run_config = CrawlerRunConfig(
        extraction_strategy=extraction_strategy,
        cache_mode=CacheMode.BYPASS
    )
    
    async with AsyncWebCrawler(config=browser_config) as crawler:
        print("⏳ Crawling and parsing webpage structure via AI...")
        result = await crawler.arun(url=target_url, config=run_config)
        
        if result.success and result.extracted_content:
            try:
                raw_data = json.loads(result.extracted_content)
                
                # Normalize response formats (handle lists vs objects)
                records = raw_data if isinstance(raw_data, list) else [raw_data]
                
                clean_records = []
                for item in records:
                    # Map out data strictly without saving source page URLs/Links
                    clean_records.append({
                        "Target Category": content_type,
                        "Name / Entity": item.get("name", "").strip(),
                        "Address / Location": item.get("address", "").strip(),
                        "Email ID": item.get("email", "").strip(),
                        "Business Type": item.get("business_type", "").strip(),
                        "Contact Info": item.get("phone_contact", "").strip()
                    })
                
                # Filter out blank noisy elements
                clean_records = [r for r in clean_records if len(r["Name / Entity"]) > 2]
                
                if clean_records:
                    df = pd.DataFrame(clean_records)
                    df.drop_duplicates(subset=["Name / Entity", "Address / Location"], inplace=True)
                    
                    # Formatting output file name safely
                    final_csv = output_name if output_name.endswith('.csv') else f"{output_name}.csv"
                    df.to_csv(final_csv, index=False, encoding='utf-8-sig')
                    
                    print(f"✔️ Successfully saved {len(clean_records)} highly-structured entries!")
                    print(f"📁 Clean CSV Saved Location: {os.path.abspath(final_csv)}")
                else:
                    print("⚠️ Webpage parsed, but no matches matching your data type were identified.")
                    
            except Exception as parse_err:
                print(f"❌ Error compiling target dataset: {parse_err}")
        else:
            print(f"❌ Web crawler failed to access the target page. Error: {result.error_message}")

if __name__ == "__main__":
    # Setting up the Command Line Interface (CLI) for GitHub Users
    parser = argparse.ArgumentParser(description="Universal AI-Driven Web Scraper (GitHub Ready)")
    
    parser.add_argument("--url", required=True, help="The target webpage URL to extract data from")
    parser.add_argument("--type", default="industrial factories or manufacturers", help="The type of data/items to extract (e.g., 'kitchen items', 'hotels')")
    parser.add_argument("--output", default="extracted_output.csv", help="Desired name for the final output CSV file")
    
    args = parser.parse_args()
    
    # Fire the async pipeline loop
    asyncio.run(scrape_any_page(args.url, args.type, args.output))