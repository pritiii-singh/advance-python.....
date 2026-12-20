"""
Project 177: XML / RSS Feed Parser Simulator
Concepts: xml.etree.ElementTree, XML node traversal, text extraction.
"""
import xml.etree.ElementTree as ET

SAMPLE_RSS = """<rss version="2.0">
  <channel>
    <title>Tech News Feed</title>
    <item>
      <title>Python 3.14 Released with Performance Boosts</title>
      <pubDate>Tue, 10 Nov 2026</pubDate>
      <link>https://example.com/python-314</link>
    </item>
    <item>
      <title>Autonomous AI Agents Transform Software Development</title>
      <pubDate>Mon, 09 Nov 2026</pubDate>
      <link>https://example.com/ai-agents</link>
    </item>
  </channel>
</rss>"""

def main():
    print("=== RSS / XML FEED PARSER ===")
    root = ET.fromstring(SAMPLE_RSS)
    channel = root.find("channel")
    channel_title = channel.find("title").text
    print(f"Feed: {channel_title}\n")

    for idx, item in enumerate(channel.findall("item"), 1):
        t = item.find("title").text
        d = item.find("pubDate").text
        link = item.find("link").text
        print(f"Article #{idx}: {t}")
        print(f"  Published: {d}")
        print(f"  URL:       {link}\n")

if __name__ == "__main__":
    main()
