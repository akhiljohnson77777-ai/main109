import requests
import random
import html
import time

def fetch_questions():
    url = "https://opentdb.com/api.php?amount=5&type=multiple"
    try:
        res = requests.get(url)
        if res.status_code == 200:
            return res.json()["results"]
        else:
            print("Error fetching questions.")
            return []
    except:
        print("Request failed.")
        return []

def run_quiz():
    questions = fetch_questions()
    score = 0

    for i, q in enumerate(questions, 1):
        question = html.unescape(q["question"])
        correct = html.unescape(q["correct_answer"])
        options = [html.unescape(opt) for opt in q["incorrect_answers"]]
        options.append(correct)
        random.shuffle(options)

        print(f"\nQ{i}: {question}")
        for idx, opt in enumerate(options, 1):
            print(f"{idx}. {opt}")

        start_time = time.time()

        while True:
            ans = input("Your answer (1-4): ")

            if ans not in ["1", "2", "3", "4"]:
                print("Invalid input. Enter 1-4.")
                continue

            if time.time() - start_time > 10:
                print("⏰ Time's up!")
                break

            selected = options[int(ans) - 1]

            if selected == correct:
                print("✅ Correct!")
                score += 1
            else:
                print(f"❌ Wrong! Correct answer: {correct}")

            break

    print(f"\n🎯 Final Score: {score}/5")

run_quiz()