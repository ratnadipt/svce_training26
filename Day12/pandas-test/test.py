import pandas as pd

# Prepare a data
data = {
  "question":[
    "What is the admission process?",
    "What is the exam fee?",
    "When does college reopen?"
  ],
  "expected_answer":[
    "Submit the admission form.",
    "The exam fee is 1000.",
    "College reopens in June."
  ],
  "actual_answer":[
    "Submit the admission form.",
    "The exam fee is 1500.",
    "College reopens after pongal 18 Jan."
  ],
  "context": [
    "Admission require a complete form.",
    "Exam fee is 1000.",
    "College reopens in June 2026."
  ]
}

df = pd.DataFrame(data)
#print(df.head()) # print first 5 rows
#print(df.shape) # print total no. of rows and cols
#df.info()

#df.to_csv("test_cases.csv")
#print("Saved successfully!")

# print(df[['question','context']])

# Filter Records
# print(df[df['context'] != "Exam fee is 1000."])

passed = df[df['expected_answer'] == df['actual_answer']]

print(passed)