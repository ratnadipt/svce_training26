import asyncio
import pandas as pd
from ragas.metrics.collections import Faithfulness, AnswerRelevancy

from ragas_config import (
    evaluator_llm,
    evaluator_embeddings
)
from evaluation_dataset import get_dataset


faithfulness = Faithfulness(llm=evaluator_llm)
answer_relevancy = AnswerRelevancy(
    llm=evaluator_llm,
    embeddings=evaluator_embeddings
)

async def evaluate_row(row):
    question = row["question"]
    answer = row["answer"]
    contexts = row["contexts"]

    f_score = await faithfulness.ascore(
        user_input=question,
        response=answer,
        retrieved_contexts=contexts,
    )
    ar_score = await answer_relevancy.ascore(
        user_input=question,
        response=answer,
    )

    return {
        "question": question,
        "answer": answer,
        "faithfulness": f_score.value,
        "answer_relevancy": ar_score.value,
    }

async def main():
    hf_dataset = get_dataset()

    # Run all rows concurrently and surface any real exceptions immediately
    results = await asyncio.gather(*(evaluate_row(row) for row in hf_dataset))

    # Convert results into DataFrame
    df = pd.DataFrame(results)

    print("\nRAGAS EVALUATION SUMMARY (MEANS)")
    print(df[["faithfulness", "answer_relevancy"]].mean())

    print("\nDETAILED REPORT")
    print(df)

    # Save report
    df.to_csv("ragas_report.csv", index=False)
    print("\nEvaluation completed!")

if __name__ == "__main__":
    asyncio.run(main())
