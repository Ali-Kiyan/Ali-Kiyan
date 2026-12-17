"""The libraries and tools the card looks for, and how it recognises each one.

(label, group, {where: names}). A repository counts once for a label when any of its names turns up:
python, lean, swift   modules the code imports
npm, php, rust, go    packages a manifest depends on
image, jvm            images in a compose file, artifacts in a Maven or Gradle file
file                  a pattern that one of the repository's paths matches
"""

LEARNING = "Learning and statistics"
WEB = "Web and apps"
DATA = "Data and services"
CHECKS = "Testing and proofs"

TOOLS = [
    ("NumPy", LEARNING, {"python": "numpy"}),
    ("PyTorch", LEARNING, {"python": "torch"}),
    ("SciPy", LEARNING, {"python": "scipy"}),
    ("pandas", LEARNING, {"python": "pandas"}),
    ("scikit-learn", LEARNING, {"python": "sklearn"}),
    ("PyMC and Stan", LEARNING, {"python": "pymc cmdstanpy pystan arviz numpyro"}),
    ("ONNX", LEARNING, {"python": "onnx onnxruntime", "npm": "onnxruntime-web onnxruntime-node", "rust": "ort"}),
    ("JAX", LEARNING, {"python": "jax"}),
    ("React", WEB, {"npm": "react"}),
    ("Next.js", WEB, {"npm": "next"}),
    ("FastAPI", WEB, {"python": "fastapi"}),
    ("Tailwind CSS", WEB, {"npm": "tailwindcss"}),
    ("Three.js", WEB, {"npm": "three"}),
    ("Express", WEB, {"npm": "express"}),
    ("SwiftUI", WEB, {"swift": "SwiftUI"}),
    ("Spring", WEB, {"jvm": "spring-boot-starter-parent spring-boot-starter spring-boot-starter-web"}),
    ("Docker", DATA, {"file": r"(^|/)(Dockerfile[^/]*|[^/]+\.dockerfile|(docker-)?compose[^/]*\.ya?ml)$"}),
    ("SQLite", DATA, {"python": "sqlite3 aiosqlite", "npm": "sqlite3 better-sqlite3 sql.js", "rust": "rusqlite",
                      "go": "github.com/mattn/go-sqlite3 modernc.org/sqlite"}),
    ("Apache Arrow", DATA, {"python": "pyarrow", "npm": "apache-arrow", "rust": "arrow parquet"}),
    ("Polars", DATA, {"python": "polars", "rust": "polars"}),
    ("PostgreSQL", DATA, {"python": "psycopg psycopg2 asyncpg pg8000", "npm": "pg postgres", "image": "postgres",
                          "rust": "tokio-postgres postgres sqlx", "go": "github.com/lib/pq github.com/jackc/pgx/v5"}),
    ("Kafka", DATA, {"python": "confluent_kafka kafka aiokafka", "npm": "kafkajs", "image": "kafka cp-kafka",
                     "go": "github.com/segmentio/kafka-go github.com/IBM/sarama"}),
    ("Spark", DATA, {"python": "pyspark", "jvm": "spark-sql spark-core"}),
    ("MongoDB", DATA, {"python": "pymongo motor", "npm": "mongoose mongodb", "image": "mongo",
                       "go": "go.mongodb.org/mongo-driver go.mongodb.org/mongo-driver/v2"}),
    ("pytest", CHECKS, {"python": "pytest"}),
    ("Playwright", CHECKS, {"npm": "@playwright/test playwright", "python": "playwright"}),
    ("Vitest", CHECKS, {"npm": "vitest"}),
    ("Hypothesis", CHECKS, {"python": "hypothesis"}),
    ("Z3", CHECKS, {"python": "z3", "npm": "z3-solver", "rust": "z3"}),
    ("Mathlib", CHECKS, {"lean": "Mathlib"}),
]
