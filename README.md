# Intercom Documentation MCP Server

A Model Context Protocol (MCP) server that provides access to Intercom's documentation through their AI chat interface.

## What This Does

This MCP server allows AI assistants (like those in Cursor) to ask questions about Intercom's API, webhooks, and documentation. It scrapes responses from Intercom's developer documentation AI chat and formats them into readable, structured responses.

## Why I Made This

Intercom doesn't have an official MCP server for their documentation, so I built this to ask questions about their API directly from Cursor without switching to a browser. Studies show that reducing context switching makes programmers more efficient, so this keeps you in your coding flow. I wanted to reduce as much context switching as possible for my upcoming interview with Intercom.

## Setup & Usage

1. **Install dependencies:**

   ```bash
   uv add mcp-server-fastmcp requests
   ```

2. **Run the MCP server:**
   ```bash
   uv run --with mcp mcp dev intercom.py
   ```

## How It Works

- Sends questions to Intercom's help system
- Gets back the answer in small pieces and puts them together
- Cleans up the formatting to make it easy to read
- Makes the information available to AI assistants through MCP

The server enables seamless access to Intercom's documentation through AI assistants, making it easier to get accurate, up-to-date information about Intercom's platform.
