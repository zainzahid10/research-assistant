import time
from research_assistant.agent import run_agent

TESTS = [
    {"question": "salam, kaise ho?", "must_have": "", "search": False},
    {"question": "Pakistan ka capital kya hai?", "must_have": "islamabad", "search": None},
    {"question": "Photosynthesis mein kaun si gas nikalti hai?", "must_have": "oxygen", "search": None},
    {"question": "Photosynthesis mein ATP kaun sa enzyme banata hai?", "must_have": "synthase", "search": None},
    {"question": "Pakistan ki aaj ki khabar kya hai?", "must_have": "", "search": True},
]

passed = 0

for test in TESTS:
    print("\nSawal:", test["question"])
    try:
        answer, sources = run_agent(test["question"], [])
        word_ok = test["must_have"] in answer.lower()
        search_ok = test["search"] is None or test["search"] == bool(sources)
        ok = word_ok and search_ok
    except Exception as e:
        print("ERROR:", e)
        ok = False

    if ok:
        passed += 1
        print("PASS")
    else:
        print("FAIL")
    time.sleep(10)

print(f"\nScore: {passed}/{len(TESTS)}")