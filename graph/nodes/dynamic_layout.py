from openai import OpenAI
import json

client = OpenAI()

def dynamic_layout(state):
    print("🎨 Synthesizing dynamic layout from retrieved templates...")

    retrieved = state.get("retrieved_templates", [])
    json_input = state.get("json_input", {})

    if not retrieved:
        raise ValueError("❌ No templates available for layout synthesis!")

    refs = [r.get("original_json", {}) for r in retrieved[:3]]

    prompt = f"""
    You are a presentation layout generator.
    Given user content and these reference layouts,
    output a valid JSON with:
    theme, background.color, style(font,font_color,accent_color),
    slides (each with layout: title, content, image → x,y,w,h fractions).
    Output ONLY JSON.
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        response_format={"type": "json_object"}
    )

    layout_json = response.choices[0].message.content
    state["layout_json"] = layout_json
    print("✅ Dynamic layout synthesized successfully.")
    return state
