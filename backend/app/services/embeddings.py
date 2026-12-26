
import time
from google import genai

from app.config import GEMINI_API_KEY

client = genai.Client(api_key=GEMINI_API_KEY)

EMBEDDING_MODEL = "gemini-embedding-001"
EMBEDDING_DIMENSIONS = 768
BATCH_SIZE = 50
DELAY_SECONDS = 35
MAX_RETRIES = 5


def generate_embeddings(texts, task_type="RETRIEVAL_DOCUMENT"):
    if not texts:
        return []

    all_embeddings = []

    total_batches = (len(texts) + BATCH_SIZE - 1) // BATCH_SIZE

    for start in range(0, len(texts), BATCH_SIZE):
        batch = texts[start:start + BATCH_SIZE]
        batch_number = (start // BATCH_SIZE) + 1

        print(
            f"Embedding batch {batch_number}/{total_batches} "
            f"({len(batch)} chunks)..."
        )

        for attempt in range(MAX_RETRIES):
            try:
                response = client.models.embed_content(
                    model=EMBEDDING_MODEL,
                    contents=batch,
                    config={
                        "task_type": task_type,
                        "output_dimensionality": EMBEDDING_DIMENSIONS,
                    },
                )

                batch_embeddings = [
                    item.values for item in response.embeddings
                ]

                if len(batch_embeddings) != len(batch):
                    raise ValueError("Embedding count does not match batch size.")

                all_embeddings.extend(batch_embeddings)
                print(f"Batch {batch_number} completed successfully.")

                break

            except Exception as error:
                error_message = str(error).lower()

                is_rate_limit = (
                    "429" in error_message
                    or "resource_exhausted" in error_message
                    or "quota" in error_message
                )

                if not is_rate_limit or attempt == MAX_RETRIES - 1:
                    raise

                wait_time = 35 * (attempt + 1)

                print(
                    f"Rate limit reached. "
                    f"Retrying in {wait_time} seconds..."
                )

                time.sleep(wait_time)

        if start + BATCH_SIZE < len(texts):
            print(f"Waiting {DELAY_SECONDS} seconds before next batch...")
            time.sleep(DELAY_SECONDS)

    print(f"Generated {len(all_embeddings)} embeddings.")

    return all_embeddings
