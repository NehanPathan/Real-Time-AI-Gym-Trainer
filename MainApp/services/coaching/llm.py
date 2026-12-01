from services.config.workout_config import PROMPT


class LLMCoach:
    """Generate concise workout coaching feedback with an OpenAI client."""

    def __init__(self, openai_client, model="gpt-6-luna"):
        self.client = openai_client
        self.model = model
        self.history = []
        self.system_prompt = PROMPT

    def give_feedback(self, event, issue):
        prompt = f"Event: {event}"
        if issue:
            prompt += f" Form Issue: {issue}"

        messages = [
            {"role": "system", "content": self.system_prompt},
            *self.history[-10:],
            {"role": "user", "content": prompt},
        ]

        response = self.client.chat.completions.create(
            model=self.model,
            messages=messages,
            reasoning_effort="none",
            temperature=0.4,
            max_completion_tokens=120,
        )

        text = (response.choices[0].message.content or "").strip()
        self.history.extend([
            {"role": "user", "content": prompt},
            {"role": "assistant", "content": text},
        ])
        self.history = self.history[-10:]
        return text
