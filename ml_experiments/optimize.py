
import requests
import optuna
import mlflow

MODEL = "qwen2.5:1.5b"
API_URL = "http://localhost:11434/api/chat"

# Test questions and expected keywords
TEST_CASES = [
    {
        "question": "What is Python?",
        "keywords": ["programming", "language"]
    },
    {
        "question": "What is AI?",
        "keywords": ["artificial intelligence"]
    }
]


mlflow.set_experiment("SmartMate_Qwen_Optimization")


def objective(trial):

    temperature = trial.suggest_float(
        "temperature", 0.1, 1.0
    )

    total_score = 0

    with mlflow.start_run(nested=True):

        for case in TEST_CASES:

            payload = {
                "model": MODEL,
                "messages": [
                    {
                        "role": "user",
                        "content": case["question"]
                    }
                ],
                "stream": False,
                "options": {
                    "temperature": temperature,
                    "num_predict": 100
                }
            }

            response = requests.post(
                API_URL,
                json=payload,
                timeout=180
            )

            response.raise_for_status()

            answer = response.json()["message"]["content"]

            answer_lower = answer.lower()

            matched = sum(
                1 for keyword in case["keywords"]
                if keyword in answer_lower
            )

            question_score = matched / len(case["keywords"])
            total_score += question_score

            print("\nQuestion:", case["question"])
            print("Answer:", answer)
            print("Score:", question_score)

        average_score = total_score / len(TEST_CASES)

        mlflow.log_param("temperature", temperature)
        mlflow.log_metric("average_keyword_score", average_score)

    return average_score


with mlflow.start_run(run_name="Qwen_Optimization"):

    study = optuna.create_study(direction="maximize")

    study.optimize(objective, n_trials=3)

    print("\nBest Temperature:")
    print(study.best_params["temperature"])

    print("\nBest Score:")
    print(study.best_value)

    mlflow.log_params(study.best_params)
    mlflow.log_metric("best_score", study.best_value)


print("\nQwen Optimization Completed!")
