from datasets import Dataset

def get_dataset():
  data = {
    "question": [
        "What is the minimum attendance?",
        "When does the academic session start?"
    ],

    "answer": [
        "Students need 80% attendance.",
        "The academic session starts on 1 July."
    ],

    "contexts": [
        ["Students must maintain 75% attendance."],
        ["The academic session starts on 1 July 2026."]
    ],

    "ground_truth": [
        "Students must maintain 75% attendance.",
        "The academic session starts on 1 July 2026."
    ]
}

  dataset = Dataset.from_dict(data)
  return dataset
