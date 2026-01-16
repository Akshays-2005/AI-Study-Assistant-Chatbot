def add_message(history, role, message, limit=6):
    history.append((role, message))
    return history[-limit:]


def build_context(system_prompt, history):
    context = system_prompt + "\n"
    for role, msg in history:
        context += f"{role}: {msg}\n"
    return context

