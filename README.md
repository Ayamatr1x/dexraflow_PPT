# 🪄 Dynamic AI Presentation Generator (LangGraph + Qdrant + OpenAI)

This project automatically generates **AI-powered PowerPoint presentations** by dynamically composing slide layouts, retrieving reference templates from **Qdrant**, and rendering polished slides using **python-pptx**.

It's designed to go beyond static templates — the system intelligently analyzes content, retrieves the best design references, and dynamically creates a new slide layout every time.

---

## 🚀 Features

- ✅ **Dynamic layout generation** using LangGraph nodes  
- ✅ **Qdrant-powered semantic template retrieval**  
- ✅ **OpenAI embeddings** for content understanding  
- ✅ **Automatic PPTX generation** with python-pptx  
- ✅ **Multi-theme support** (backgrounds, colors, fonts)  
- ✅ **Modular graph design** (easily extend nodes)

---

## 🧩 Architecture Overview

```mermaid
flowchart LR
A[User JSON Input] --> B[LangGraph Workflow]
B --> C[Embedding Node]
C --> D[Qdrant Template Retrieval]
D --> E[Dynamic Layout Node]
E --> F[PPTX Generation Node]
F --> G[enhanced_presentation.pptx]
```

---

## 📂 Folder Structure

```
projectroot/
├── main.py                     # Entry point for running the pipeline
├── init_qdrant.py              # Qdrant connection & initialization
├── graph/
│   ├── graph_def.py            # Defines LangGraph workflow
│   ├── nodes/
│   │   ├── embed_content.py    # Embeds the input text
│   │   ├── retrieve_template.py# Retrieves top-matching templates
│   │   ├── dynamic_layout.py   # Synthesizes new layout JSON
│   │   ├── generate_ppt.py     # Converts layout JSON to PowerPoint
│   │   └── utils.py            # Helper utilities
├── test_input.json             # Example JSON for input slides
├── requirements.txt            # Dependencies
└── README.md                   # You're reading it :)
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the Repository

```bash
git clone https://github.com/<your-username>/dynamic-ppt-generator.git
cd dynamic-ppt-generator
```

### 2️⃣ Create and Activate Virtual Environment

```bash
python3 -m venv venv
source venv/bin/activate  # (on Windows: venv\Scripts\activate)
```

### 3️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

### 4️⃣ Setup Environment Variables

Create a `.env` file in the root folder:

```ini
OPENAI_API_KEY=your_openai_key
QDRANT_URL=https://your-qdrant-cluster-url
QDRANT_API_KEY=your_qdrant_api_key
```

---

## 🧪 Example Run

### Using a test input JSON

```bash
python main.py test_input.json
```

### Example test_input.json

```json
{
  "title": "EcoFlow - GreenTech for a Sustainable Future",
  "subtitle": "Innovating Renewable Energy Solutions",
  "theme": "corporate",
  "slides": [
    {
      "slide_number": 1,
      "type": "title",
      "content": {
        "text": [
          "EcoFlow - GreenTech for a Sustainable Future",
          "Innovating Renewable Energy Solutions"
        ]
      }
    },
    {
      "slide_number": 2,
      "type": "content",
      "title": "Our Mission",
      "content": {
        "text": [
          "EcoFlow is redefining how clean energy is harnessed and stored for everyday use.",
          "Our mission is to make renewable energy affordable, efficient, and globally accessible."
        ]
      }
    }
  ]
}
```

---

## 🧠 How It Works

| Stage | Node | Description |
|-------|------|-------------|
| 1️⃣ | Embed Node | Creates semantic embedding for the project |
| 2️⃣ | Retrieve Node | Finds similar templates in Qdrant |
| 3️⃣ | Dynamic Layout Node | Synthesizes a new, unique layout |
| 4️⃣ | Generate PPT Node | Renders the layout as a PowerPoint deck |

Each run results in a new composition — not a reused template.

---

## 📦 Output

After a successful run, you'll find:

```
enhanced_presentation.pptx
```

**Example:**
🎨 "EcoFlow - GreenTech for a Sustainable Future" → dynamically styled green-toned corporate slides

---

## 🧰 Requirements

All dependencies are listed in `requirements.txt`, but key packages include:

```
langgraph
openai
qdrant-client
python-pptx
requests
python-dotenv
```

---

## 🧑‍💻 Development Tips

**To run locally with debugging:**

```bash
python main.py test_input.json --debug
```

**To clear Qdrant:**

```bash
python init_qdrant.py --reset
```

**To view embeddings:**

```bash
python sanitycheck.py
```

---

## 🌐 Roadmap

- [ ] Add visual theme randomization
- [ ] Support charts from JSON data
- [ ] Live React canvas preview
- [ ] Human-in-the-loop layout editing

