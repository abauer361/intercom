import requests
import json
import re
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("intercom")

def intercom_ai_api(question: str) -> str:
    url = "https://developers.intercom.com/_ask-ai"

    payload = "{\"text\":\"" + question + "\",\"history\":[],\"locale\":\"default_locale\",\"filter\":[]}"
    headers = {
    'accept': '*/*',
    'accept-language': 'en-US,en;q=0.9',
    'content-type': 'text/plain;charset=UTF-8',
    'origin': 'https://developers.intercom.com',
    'priority': 'u=1, i',
    'referer': 'https://developers.intercom.com/docs/build-an-integration/getting-started',
    'sec-ch-ua': '"Not)A;Brand";v="8", "Chromium";v="138", "Google Chrome";v="138"',
    'sec-ch-ua-mobile': '?0',
    'sec-ch-ua-platform': '"macOS"',
    'sec-fetch-dest': 'empty',
    'sec-fetch-mode': 'cors',
    'sec-fetch-site': 'same-origin',
    'traceparent': '00-e59ddb36a4a5815934a7d211a6f483f9-2f4df7b66d1f0ce0-01',
    'user-agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/138.0.0.0 Safari/537.36',
    'Cookie': 'gtm_id=8d70f208-44c4-4f18-8249-0e7402c3bd98; _gcl_au=1.1.1556022965.1754941906; intercom-id-tx2p130c=05845430-562e-43a9-97be-975d3030e211; intercom-device-id-tx2p130c=d30ba795-9ad5-4eef-9ca9-94d0535f9e28; _rdt_uuid=1754941907226.5a07f671-8a9a-4ce2-9042-aa7e28b19984; OptanonAlertBoxClosed=2025-08-19T22:17:55.299Z; _uetvid=9d72e56076ec11f0ac48ab35d2dc4624; _ga_8VQ6F1K67R=GS2.1.s1755709708$o5$g0$t1755709771$j58$l0$h0; redoc.appStore={%22isSidebarOpened%22:true%2C%22activeMimeName%22:%22%22%2C%22layout%22:%22three-panel%22%2C%22language%22:%22%22%2C%22environment%22:%22%22%2C%22userClaims%22:{}}; _ga=GA1.2.665139762.1754941908; _gid=GA1.2.1576634223.1756075387; OptanonConsent=isGpcEnabled=0&datestamp=Sun+Aug+24+2025+15%3A43%3A33+GMT-0700+(Pacific+Daylight+Time)&version=202405.2.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=2df18995-5d0a-4342-b592-4d8cb94cbd5b&interactionCount=2&isAnonUser=1&landingPath=NotLandingPage&groups=C0004%3A1&AwaitingReconsent=false&intType=3&geolocation=US%3BCA; intercom-session-tx2p130c=ZzZFdXJKMmxiQXNPRGV3RmMzbDJzRWtoemlBNkRrWDE0bkEva1BQTkFvaFMzVmIzTnNnblNhM2poNUlLSmR6UWhCTVlEc2tWK0ZmUXNnNldXQlRGQk9YM1hqZHJoUWFNMTN2cGRxTzNkVFU9LS1WTlJ5UGl4dTVIUmc4RnJKYTk4OTNRPT0=--0efb5aecbecc8e62baa0506dcb71a0bb15348924; OptanonConsent=isGpcEnabled=0&datestamp=Sun+Aug+24+2025+16%3A25%3A29+GMT-0700+(Pacific+Daylight+Time)&version=202505.1.0&browserGpcFlag=0&isIABGlobal=false&hosts=&consentId=2df18995-5d0a-4342-b592-4d8cb94cbd5b&interactionCount=2&isAnonUser=1&landingPath=NotLandingPage&groups=C0004%3A1&AwaitingReconsent=false&intType=3&geolocation=US%3BCA; OptanonAlertBoxClosed=2025-08-24T23:25:29.024Z'
    }
    
    response = requests.request("POST", url, headers=headers, data=payload)
    
    # Parse the SSE response and combine answers
    answer = ""
    
    try:
        # Split the response by lines to process SSE format
        lines = response.text.strip().split('\n')
        
        for line in lines:
            if line.startswith('data: '):
                # Extract the JSON data after "data: "
                json_str = line[6:]  # Remove "data: " prefix
                
                try:
                    data = json.loads(json_str)
                    
                    # Check if this data contains an "answer" field
                    if "answer" in data:
                        # Add this answer to our combined answer
                        answer += data["answer"]
                        
                except json.JSONDecodeError as e:
                    # Skip lines that aren't valid JSON
                    continue
                    
    except Exception as e:
        print(f"Error parsing response: {e}")
        answer = "Error occurred while parsing the response"
    
    return answer

# --- Tool: Ask Intercom Documentation's AI A Question ---
@mcp.tool()
def ask_intercom_documentation(question: str) -> str:
    """Ask Intercom Documentation's AI A Question"""
    return intercom_ai_api(question)

# --- Entry point ---
if __name__ == "__main__":
    # print(ask_intercom_documentation("How can I set up Intercom on my website?"))
    mcp.run(transport="stdio") # Starts the MCP server
