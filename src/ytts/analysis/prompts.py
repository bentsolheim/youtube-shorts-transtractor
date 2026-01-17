"""Prompt templates for LLM analysis."""

ANALYSIS_PROMPT = """Analyze this YouTube video transcript and extract structured information.

Video Title: {title}
Channel: {channel}
Duration: {duration}

Transcript:
{transcript}

Provide your analysis in the following JSON format:
{{
  "primary_category": "one of: technology, education, entertainment, business, science, lifestyle, news, creative, other",
  "subcategory": "more specific subcategory within the primary category",
  "summary": "2-3 sentence summary of the video content",
  "takeaways": ["key point 1", "key point 2", "key point 3"],
  "topics": ["main topic 1", "main topic 2", "main topic 3"],
  "tags": ["relevant", "search", "tags", "for", "categorization"]
}}

Guidelines:
- Primary categories: technology (programming, hardware, AI/ML), education (tutorials, courses), entertainment (comedy, music, gaming), business (entrepreneurship, finance), science (physics, biology), lifestyle (health, fitness, cooking), news (current events), creative (art, design, filmmaking)
- Keep summary concise but informative
- Extract 3-5 key takeaways
- Identify 3-5 main topics/themes
- Generate 5-10 relevant tags for searchability
- IMPORTANT: Properly escape any double quotes inside string values with backslash (e.g., "He said \\"hello\\"")
- Use single quotes for emphasis within text instead of double quotes when possible

Respond with only the JSON object, no additional text."""

CATEGORIES = {
    "technology": ["programming", "software", "hardware", "AI/ML", "web_dev", "mobile", "devops", "security"],
    "education": ["tutorial", "explainer", "course", "lecture", "how-to", "tips"],
    "entertainment": ["comedy", "music", "gaming", "vlog", "podcast", "review"],
    "business": ["entrepreneurship", "finance", "marketing", "productivity", "career", "investing"],
    "science": ["physics", "biology", "chemistry", "space", "environment", "medicine"],
    "lifestyle": ["health", "fitness", "cooking", "travel", "fashion", "home"],
    "news": ["current_events", "politics", "analysis", "documentary", "interview"],
    "creative": ["art", "design", "filmmaking", "photography", "writing", "music_production"],
    "other": ["miscellaneous"],
}
