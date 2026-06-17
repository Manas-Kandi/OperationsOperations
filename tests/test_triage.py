from app.triage import build_user_prompt, parse_json_object


def test_build_user_prompt_includes_context():
    prompt = build_user_prompt("Example text", "Support ticket")
    assert "Example text" in prompt
    assert "Support ticket" in prompt


def test_parse_json_object_extracts_json_from_wrapped_text():
    raw = "Here you go:\n{\"category\":\"bug\",\"priority\":\"high\",\"routing\":\"support\",\"confidence\":0.9,\"summary\":\"x\",\"reasoning\":\"y\",\"next_action\":\"z\"}\nThanks"
    payload = parse_json_object(raw)
    assert payload["category"] == "bug"

