import gradio as gr
import os
from prompts import SYSTEM_PROMPT_BASE, GENRE_INSTRUCTIONS, IMAGE_PROMPT_PREFIX

def generate_folktale(story_text: str, genre: str, temperature: float) -> str:
    """
    Generate a folktale (text + illustration) from a family story snippet.
    Returns a Markdown string with the story and an embedded DALL·E image.
    """
    api_key = os.getenv("OPENAI_API_KEY")
    if not api_key:
        return (
            "⚠️ **API key missing** — set `OPENAI_API_KEY` in this Space's secrets "
            "to enable inference."
        )

    from openai import OpenAI
    client = OpenAI(api_key=api_key)

    # Build prompts
    system_prompt = f"{SYSTEM_PROMPT_BASE}\n\n{GENRE_INSTRUCTIONS[genre]}"
    user_prompt = (
        f"Here is a family story snippet:\n\n{story_text}\n\n"
        f"Please craft a {genre.lower()} based on this snippet."
    )

    # --- Text generation ---
    try:
        resp = client.chat.completions.create(
            model="gpt-4o-mini",
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
            temperature=temperature,
            max_tokens=1500,
        )
        story = resp.choices[0].message.content
    except Exception as e:
        return f"⚠️ **Text generation error:** {e}"

    # --- Image generation ---
    image_prompt = IMAGE_PROMPT_PREFIX + story[:500]
    try:
        img_resp = client.images.generate(
            model="dall-e-3",
            prompt=image_prompt,
            n=1,
            size="1024x1024",
        )
        image_url = img_resp.data[0].url
    except Exception as e:
        return f"**Your {genre}**\n\n{story}\n\n*(Image generation failed: {e})*"

    # --- Assemble Markdown output ---
    markdown = f"## Your {genre}\n\n{story}\n\n![Folktale illustration]({image_url})"
    return markdown


# ── Gradio UI ──────────────────────────────────────────────────────────────

with gr.Blocks(title="Family Folktale Weaver") as demo:
    gr.Markdown(
        "# Family Folktale Weaver\n"
        "Turn your family memories into illustrated folktales from around the world."
    )

    with gr.Row():
        story_input = gr.Textbox(
            label="Your family story snippet",
            placeholder="Paste a memory or anecdote…",
            lines=5,
        )
        genre_dropdown = gr.Dropdown(
            choices=["Fairy Tale", "Legend", "Myth"],
            label="Genre",
            value="Fairy Tale",
        )

    temperature_slider = gr.Slider(
        minimum=0.0, maximum=1.0, value=0.7, label="Creativity"
    )

    generate_btn = gr.Button("Weave Folktale")
    output = gr.Markdown(label="Your Folktale")

    gr.Examples(
        examples=[
            [
                "My grandmother used to tell me about the time she walked three miles to school in the snow, uphill both ways. She always said it built character.",
                "Legend",
                0.7,
            ],
            [
                "During the war, my great-uncle hid a family of strangers in his basement for two years. They became lifelong friends.",
                "Fairy Tale",
                0.8,
            ],
            [
                "Our family has a tradition of eating black-eyed peas on New Year's Day for good luck. My great-grandmother started it after a particularly harsh winter.",
                "Myth",
                0.6,
            ],
        ],
        inputs=[story_input, genre_dropdown, temperature_slider],
        outputs=output,
        fn=generate_folktale,
    )

    generate_btn.click(
        fn=generate_folktale,
        inputs=[story_input, genre_dropdown, temperature_slider],
        outputs=output,
    )

if __name__ == "__main__":
    demo.launch()
# good enough
# hmm
# idk
# tweak
# good enough
