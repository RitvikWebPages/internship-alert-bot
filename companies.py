"""
The big-name companies the bot is allowed to email about.

A posting only reaches the inbox if its company matches one of these names.
Add or delete a line to change what you hear about.

A name matches when the posting's company equals it or starts with it as whole
words, ignoring case and punctuation: "Amazon" covers "Amazon Web Services",
while "Meta" does not cover "Metal Works" and "Apple" does not cover "Applebee's".
"""
import re

BIG_COMPANIES = [
    # Big tech
    "Amazon", "AWS", "Annapurna Labs", "Apple", "Google", "Alphabet",
    "Google DeepMind", "DeepMind", "Meta", "Microsoft", "Netflix", "NVIDIA",
    "Tesla", "LinkedIn", "GitHub", "YouTube", "TikTok", "ByteDance", "X Development",
    # AI labs
    "OpenAI", "Anthropic", "xAI", "Perplexity", "Mistral AI", "Scale AI",
    "Databricks", "Snowflake", "Palantir", "Hugging Face", "Cohere",
    # Robotics and self-driving
    "Waymo", "Zoox", "Aurora", "Nuro", "Motional", "Wayve", "Cruise",
    "Boston Dynamics", "Figure", "Agility Robotics", "Skydio", "Zipline",
    "Intuitive Surgical", "Intuitive", "Symbotic", "Neuralink",
    "Physical Intelligence", "Toyota Research Institute",
    # Cars and heavy equipment
    "Rivian", "Lucid", "Lucid Motors", "General Motors", "Ford", "Toyota",
    "Honda", "BMW", "Mercedes-Benz", "Volkswagen", "Hyundai", "Nissan",
    "John Deere", "Caterpillar", "Cummins",
    # Chips and hardware
    "AMD", "Intel", "Qualcomm", "Broadcom", "Arm", "Micron", "Texas Instruments",
    "Analog Devices", "Marvell", "NXP", "STMicroelectronics", "Infineon",
    "onsemi", "Microchip Technology", "Renesas", "GlobalFoundries", "TSMC",
    "ASML", "KLA", "Lam Research", "Applied Materials", "Synopsys", "Cadence",
    "Cadence Design Systems", "Samsung", "SK hynix", "Sony", "LG",
    "Western Digital", "Seagate", "Cerebras", "Arista Networks", "Altera",
    # Electronics, industrial, energy
    "Cisco", "Dell", "HP", "Hewlett Packard Enterprise", "HPE", "IBM", "Lenovo",
    "Garmin", "Bose", "Logitech", "GoPro", "Motorola", "Nokia",
    "Ericsson", "Siemens", "Bosch", "Robert Bosch", "ABB", "Schneider Electric",
    "Rockwell Automation", "Emerson", "Emerson Electric", "Honeywell", "GE", "GE Vernova",
    "GE Aerospace", "GE HealthCare", "General Electric", "Philips", "Hitachi",
    "Panasonic", "Keysight", "3M", "Medtronic", "Johnson & Johnson", "Abbott",
    "Boston Scientific", "Stryker", "Airbus", "Rolls-Royce", "Disney",
    "The Walt Disney Company", "Walt Disney",
    # Software and internet
    "Adobe", "Salesforce", "Oracle", "SAP", "ServiceNow", "Workday", "Intuit",
    "Atlassian", "Uber", "Lyft", "Airbnb", "DoorDash", "Instacart", "Pinterest",
    "Snap", "Reddit", "Spotify", "Discord", "Roblox", "Epic Games", "Riot Games",
    "Electronic Arts", "Blizzard Entertainment", "Activision", "Unity", "Zoom",
    "Dropbox", "Slack", "Shopify", "eBay", "PayPal", "Block", "Square", "Stripe",
    "Coinbase", "Robinhood", "Plaid", "Ramp", "Figma", "Notion", "Datadog",
    "Cloudflare", "MongoDB", "Okta", "CrowdStrike", "Palo Alto Networks",
    "Splunk", "Twilio", "HubSpot", "DocuSign", "Akamai", "NetApp", "Nutanix",
    "VMware", "Red Hat", "Tencent", "Bloomberg", "Autodesk", "Expedia",
    "Duolingo", "BlackBerry", "Accenture", "Deloitte", "PwC",
    "PricewaterhouseCoopers",
    # Finance
    "JPMorgan", "JP Morgan", "J.P. Morgan", "JPMorgan Chase", "JPMorganChase",
    "Goldman Sachs", "Morgan Stanley", "BlackRock", "Capital One", "Visa",
    "Mastercard", "American Express", "Citadel", "Citadel Securities",
    "Jane Street", "Two Sigma", "Hudson River Trading", "Jump Trading",
    "Optiver", "DRW", "Susquehanna", "Citi", "Wells Fargo",
    "Fidelity Investments", "IMC", "D. E. Shaw", "Akuna Capital", "Point72",
    # Retail and telecom
    "Walmart", "Target", "Costco", "Home Depot", "The Home Depot", "Nike",
    "FedEx", "UPS", "Verizon", "AT&T", "T-Mobile", "Comcast",
]

# These names are also ordinary words, or the start of unrelated company names
# ("Block Imaging", "Target Hospitality"), so they must match in full.
EXACT_ONLY = {
    "aurora", "figure", "block", "square", "target", "unity", "ramp", "notion",
    "discord", "zoom", "slack", "snap", "arm", "cruise", "intuitive", "ge",
    "imc", "lg", "stripe", "plaid", "visa", "emerson", "x development", "ford",
    "abbott", "cadence", "citi", "lucid", "meta", "oracle", "apple",
}

# Legal endings and common tails that don't change which company it is.
_TAIL_RE = re.compile(
    r"( (inc|incorporated|corp|corporation|co|company|llc|ltd|limited|plc|ag|"
    r"group|holdings|technologies|technology|platforms|innovation|motor|motors))+$"
)


def normalize(name: str) -> str:
    text = (name or "").lower().replace("&", " and ").replace("'", "")
    return re.sub(r"[^a-z0-9]+", " ", text).strip()


_PATTERNS = {normalize(name) for name in BIG_COMPANIES}
_EXACT = {normalize(name) for name in EXACT_ONLY}


def is_big_company(company: str) -> bool:
    name = normalize(company)
    if not name:
        return False
    if name in _PATTERNS or _TAIL_RE.sub("", name) in _PATTERNS:
        return True
    return any(
        name.startswith(p + " ") for p in _PATTERNS if p not in _EXACT
    )
