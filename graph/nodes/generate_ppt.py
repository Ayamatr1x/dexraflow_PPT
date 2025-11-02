from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
from io import BytesIO
import requests
import json

def generate_ppt(state):
    print("🎨 Generating PowerPoint from synthesized layout...")

    layout_json = state.get("layout_json")
    if isinstance(layout_json, str):
        layout_json = json.loads(layout_json)

    json_input = state.get("json_input", {})

    prs = Presentation()

    # Define global theme colors / fonts
    theme = layout_json.get("theme", "modern-blue")
    background_color = layout_json.get("background", {}).get("color", "#FFFFFF")
    font_color = layout_json.get("style", {}).get("font_color", "#000000")
    font_name = layout_json.get("style", {}).get("font", "Poppins")
    accent_color = layout_json.get("style", {}).get("accent_color", "#1E88E5")

    for slide_data in json_input.get("slides", []):
        slide = prs.slides.add_slide(prs.slide_layouts[6])  # Blank slide

        # 🎨 Background
        fill = slide.background.fill
        fill.solid()
        rgb = RGBColor.from_string(background_color.strip("#"))
        fill.fore_color.rgb = rgb

        # 🧠 Title
        if "title" in slide_data:
            title_box = slide.shapes.add_textbox(Inches(1), Inches(0.5), Inches(8), Inches(1))
            tf = title_box.text_frame
            p = tf.add_paragraph()
            p.text = slide_data["title"]
            p.font.bold = True
            p.font.size = Pt(32)
            p.font.name = font_name
            p.font.color.rgb = RGBColor.from_string(accent_color.strip("#"))

        # 📝 Content
        if "content" in slide_data and "text" in slide_data["content"]:
            text_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(3))
            tf = text_box.text_frame
            for t in slide_data["content"]["text"]:
                p = tf.add_paragraph()
                p.text = t
                p.font.size = Pt(18)
                p.font.name = font_name
                p.font.color.rgb = RGBColor.from_string(font_color.strip("#"))

        # 📊 Bullets
        elif "content" in slide_data and "bullets" in slide_data["content"]:
            bullet_box = slide.shapes.add_textbox(Inches(1), Inches(2), Inches(8), Inches(3))
            tf = bullet_box.text_frame
            for bullet in slide_data["content"]["bullets"]:
                p = tf.add_paragraph()
                p.text = bullet
                p.level = 0
                p.font.size = Pt(18)
                p.font.name = font_name
                p.font.color.rgb = RGBColor.from_string(font_color.strip("#"))

        # 🖼️ Image
        if "image_url" in slide_data.get("content", {}):
            try:
                img_url = slide_data["content"]["image_url"]
                response = requests.get(img_url)
                if response.status_code == 200:
                    image_data = BytesIO(response.content)
                    slide.shapes.add_picture(image_data, Inches(5), Inches(2), width=Inches(3))
            except Exception as e:
                print(f"⚠️ Failed to load image: {e}")

    prs.save("enhanced_presentation.pptx")
    print("✅ Presentation saved → enhanced_presentation.pptx")
    return state
