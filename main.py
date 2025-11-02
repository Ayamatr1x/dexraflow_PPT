import json
import sys
from graph.graph_def import build_graph

def main():
    app = build_graph()

    # ✅ Allow passing a JSON file path as CLI argument
    if len(sys.argv) > 1:
        json_path = sys.argv[1]
        print(f"\n📂 Loading input from: {json_path}")
        with open(json_path, "r") as f:
            input_json = json.load(f)
    else:
        print("\n⚠️ No input file provided. Using default Weez.AI example.")
        input_json = {
            "title": "Weez.AI - The Future of Intelligent File Management",
            "subtitle": "Where AI meets cloud simplicity",
            "theme": "modern",
            "slides": [
                {"slide_number": 1, "title": "Welcome to Weez.AI", "type": "title", "content": {"text": ["Revolutionizing how teams interact with their data."]}},
                {"slide_number": 2, "title": "The Problem", "type": "content", "content": {"bullets": ["Teams waste 30% of time searching for files.", "Cloud platforms are fragmented and unintelligent.", "Context switching kills productivity."]}},
                {"slide_number": 3, "title": "The Solution", "type": "content", "content": {"bullets": ["An AI agent that understands your files.", "Smart search, summarization, and context memory.", "Seamless integrations with Google Drive, Slack, and Notion."]}},
                {"slide_number": 4, "title": "How It Works", "type": "image", "content": {"text": ["Weezy Cloud + AI Brain + Integrations"], "image_url": "https://cdn.weez.ai/architecture-diagram.png"}},
                {"slide_number": 5, "title": "Market Opportunity", "type": "chart", "content": {"chart_data": {"type": "bar", "labels": ["AI SaaS", "File Management", "Productivity Tools"], "values": [80, 60, 70]}}},
                {"slide_number": 6, "title": "Our Traction", "type": "content", "content": {"bullets": ["10,000+ users in beta phase.", "Partnered with 3 enterprise clients.", "Backed by strong technical foundation."]}},
                {"slide_number": 7, "title": "Vision 2025", "type": "quote", "content": {"quote": {"text": "We aim to build a $10B AI company by making work effortless.", "author": "Shakil Sayyad, Founder & CEO"}}},
                {"slide_number": 8, "title": "Thank You", "type": "summary", "content": {"text": ["Let's redefine productivity together."], "image_url": "https://cdn.weez.ai/thank-you.png"}}
            ]
        }

    print("\n============================================================")
    print(f"🚀 Running query: {input_json.get('title', 'Untitled Presentation')}")
    print("============================================================")

    result = app.invoke({"json_input": input_json})
    print("\n✅ Final Result:\n", result)

if __name__ == "__main__":
    main()
