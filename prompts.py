# ── System prompt base ──────────────────────────────────────────────
SYSTEM_PROMPT_BASE = (
    "You are a master storyteller who specializes in turning fragmented family "
    "memories into cohesive, illustrated folktales. Weave the user's snippet "
    "into a complete narrative with a clear beginning, middle, and end. Use "
    "vivid, sensory language and maintain the tone of the chosen genre. "
    "The story should feel timeless and culturally resonant."
)

# ── Genre-specific instructions ──────────────────────────────────────
GENRE_INSTRUCTIONS = {
    "Fairy Tale": (
        "Write a fairy tale. Include elements like a humble protagonist, a "
        "magical helper, a moral lesson, and a happily-ever-after ending. "
        "Use classic fairy-tale language (\"Once upon a time…\", \"…and they lived "
        "happily ever after\")."
    ),
    "Legend": (
        "Write a legend. Ground the story in a specific time and place, "
        "often with a heroic figure or a supernatural event. The tone should be "
        "serious and awe-inspiring, as if the tale has been passed down through "
        "generations. Include a touch of historical or cultural detail."
    ),
    "Myth": (
        "Write a myth. Explain a natural phenomenon, a cultural tradition, or "
        "a universal truth through the actions of gods, spirits, or ancestral "
        "beings. Use elevated, poetic language and a sense of cosmic scale."
    ),
}

# ── Prefix for DALL·E image prompts ─────────────────────────────────
IMAGE_PROMPT_PREFIX = (
    "Illustration for a folktale, storybook style, vibrant colors, "
    "whimsical yet detailed: "
)
