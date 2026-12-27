import json


def print_history(messages):
    print("\n=== Agent history ===")
    for i, msg in enumerate(messages):
        # tool results are dicts; everything else may be an SDK object
        role = msg["role"] if isinstance(msg, dict) else msg.role

        if role == "assistant":
            if msg.tool_calls:
                for tc in msg.tool_calls:
                    args = json.loads(tc.function.arguments or "{}")
                    print(f"{i}. assistant -> {tc.function.name}({args})  [id={tc.id}]")
            else:
                print(f"{i}. assistant (final): {msg.content[:80]}")
        elif role == "tool":
            print(f"{i}. tool [{msg['tool_call_id']}] -> {msg['content'][:80]}")
        else:
            content = msg["content"] if isinstance(msg, dict) else msg.content
            print(f"{i}. {role}: {content[:80]}")