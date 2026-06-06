# 🚀 Universal AI-Driven Web Scraper

A modern, robust, and highly dynamic web crawler powered by [Crawl4AI](https://github.com/unclecode/crawl4ai) and OpenAI's GPT-4o-mini. This application allows you to extract precise, structured entities from any webpage into a clean CSV format, avoiding noisy boilerplate text, side navigation links, and generic hyperlinked URLs.

---

## ✨ Features

- **🧠 LLM-Powered Extraction:** Dynamically parse webpage content based on natural language instructions using OpenAI's `gpt-4o-mini`.
- **🛠️ Flexible Schemas:** Pre-configured with a robust `Pydantic` schema (`GenericBusinessDetail`) targeting name, location/address, email, business category, and contact details.
- **🛡️ Anti-Bot Bypass:** Uses browser configurations like custom agent arguments and headless mode to bypass simple crawler protection.
- **🧹 Noise Filtering:** Automatically filters out trailing source links, navigation elements, or empty results to deliver a pristine dataset.
- **📊 Duplicate Handling:** Built-in deduplication based on entity name and location before CSV generation.

---

## 📋 Prerequisites

Before running the scraper, ensure you have:
1. **Python 3.8 or higher** installed.
2. An **OpenAI API Key** with access to GPT-4o-mini.

---

## ⚙️ Installation & Setup

Follow these simple steps to set up the scraper:

### 1. Install Dependencies
Install all required libraries using `pip`:
```bash
pip install -r requirements.txt
```

### 2. Configure Crawl4AI
Initialize the Crawl4AI environment and download the necessary browser binaries (Playwright chromium):
```bash
crawl4ai-setup
```
*(Alternatively, if `crawl4ai-setup` is not in your PATH or fails, you can run: `playwright install`)*

### 3. Set OpenAI API Key
The LLM extraction strategy requires an OpenAI API key. Set it as an environment variable in your terminal:

**On Windows (Command Prompt):**
```cmd
set OPENAI_API_KEY=your-api-key-here
```

**On Windows (PowerShell):**
```powershell
$env:OPENAI_API_KEY="your-api-key-here"
```

**On macOS / Linux (Bash/Zsh):**
```bash
export OPENAI_API_KEY="your-api-key-here"
```

---

## 🚀 Usage

Execute the scraper from your terminal using the following command structure:

```bash
python scraper.py --url "ADD WEBSITE PAGE LINK" --type "kitchen items" --output "my_data.csv"
```

### Command-Line Arguments

| Argument | Required | Default | Description |
|---|---|---|---|
| `--url` | **Yes** | *None* | The target website/page link you want to scrape. |
| `--type` | No | `industrial factories or manufacturers` | The specific category of items/entities to look for (e.g. `kitchen items`, `hotels`, `distributors`). |
| `--output` | No | `extracted_output.csv` | The file name or path for the generated CSV dataset. |

---

## 💡 Example Executions

### Example 1: Extracting Kitchen Equipment Suppliers
```bash
python scraper.py --url "https://example.com/suppliers/kitchen" --type "kitchen items" --output "kitchen_suppliers.csv"
```

### Example 2: Extracting Hotels in a Directory
```bash
python scraper.py --url "https://example.com/hotels-list" --type "hotels" --output "hotels_list.csv"
```

---

## 📁 Output CSV Structure

The generated CSV file will have the following clean columns:

1. **Target Category**: The text category requested during extraction (e.g., `kitchen items`).
2. **Name / Entity**: Official name of the business or factory.
3. **Address / Location**: Geographic or postal address.
4. **Email ID**: Corporate or contact email address.
5. **Business Type**: Entity category (e.g. Manufacturer, Supplier, Store).
6. **Contact Info**: Phone numbers or contact person details.

---

## 🛠️ Troubleshooting

- **Error: Playwright dependencies or browser not found?**
  Run `playwright install` to ensure chromium dependencies are fully configured.
- **Error: `OpenAI API Key not found`?**
  Ensure the `OPENAI_API_KEY` environment variable is successfully set in the terminal session you are running the script in. You can verify it in PowerShell by running `echo $env:OPENAI_API_KEY`.
