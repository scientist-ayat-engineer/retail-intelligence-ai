import os

def llm(system, user):
    """Groq answer, or None if no key / call fails (the app then shows raw evidence)."""
    if not os.getenv("GROQ_API_KEY"):
        return None
    try:
        from groq import Groq
        r = Groq().chat.completions.create(
            model=os.getenv("GROQ_MODEL", "openai/gpt-oss-120b"), temperature=0,
            messages=[{"role": "system", "content": system}, {"role": "user", "content": user}])
        return r.choices[0].message.content
    except Exception as e:
        print("Groq error:", e)
