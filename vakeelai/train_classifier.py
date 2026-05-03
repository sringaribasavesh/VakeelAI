"""
train_classifier.py
═══════════════════════════════════════════════════════════════
Fine-tune Legal-BERT on the CUAD dataset for clause classification.

USAGE:
  python train_classifier.py

REQUIREMENTS (already in requirements.txt):
  pip install transformers torch datasets scikit-learn pandas

This script:
  1. Downloads the CUAD dataset from HuggingFace (~300 MB)
  2. Prepares clause text → label pairs
  3. Fine-tunes nlpaueb/legal-bert-base-uncased
  4. Saves the model to ml/classifier/model/
  5. Prints accuracy and classification report

After training, VakeelAI automatically loads this model.
═══════════════════════════════════════════════════════════════
"""

import os
import sys
import json
import pandas as pd
import numpy as np
from pathlib import Path

# ── Labels ────────────────────────────────────────────────────────────────────
CLAUSE_LABELS = [
    "Confidentiality / NDA",
    "Termination",
    "Indemnification",
    "Arbitration / Dispute Resolution",
    "Governing Law",
    "Intellectual Property",
    "Payment / Compensation",
    "Limitation of Liability",
    "Warranty / Representations",
    "Assignment",
    "Force Majeure",
    "Non-Compete / Non-Solicitation",
    "Renewal / Term",
    "Notice",
    "Amendment / Modification",
    "General / Miscellaneous",
]

LABEL2ID = {l: i for i, l in enumerate(CLAUSE_LABELS)}
ID2LABEL  = {i: l for l, i in LABEL2ID.items()}

BASE_DIR   = Path(__file__).parent
MODEL_DIR  = BASE_DIR / "ml" / "classifier" / "model"
DATA_DIR   = BASE_DIR / "ml" / "classifier"

MODEL_NAME = "nlpaueb/legal-bert-base-uncased"


# ─────────────────────────────────────────────────────────────────────────────
# STEP 1 — Build training data
# ─────────────────────────────────────────────────────────────────────────────

def build_dataset_from_cuad():
    """
    Download CUAD from HuggingFace and map to our label set.
    Returns a pandas DataFrame with columns: text, label
    """
    print("[Data] Loading CUAD dataset from HuggingFace …")
    from datasets import load_dataset

    cuad = load_dataset("theatticusproject/cuad", trust_remote_code=True)
    train_data = cuad["train"]

    # CUAD has 41 clause-type columns. We map them to our 16 labels.
    CUAD_LABEL_MAP = {
        "Document Name":                    "General / Miscellaneous",
        "Parties":                          "General / Miscellaneous",
        "Agreement Date":                   "General / Miscellaneous",
        "Effective Date":                   "Renewal / Term",
        "Expiration Date":                  "Renewal / Term",
        "Renewal Term":                     "Renewal / Term",
        "Notice Period To Terminate Renewal": "Notice",
        "Governing Law":                    "Governing Law",
        "Most Favored Nation":              "General / Miscellaneous",
        "Non-Compete":                      "Non-Compete / Non-Solicitation",
        "Exclusivity":                      "Non-Compete / Non-Solicitation",
        "No-Solicit Of Customers":          "Non-Compete / Non-Solicitation",
        "No-Solicit Of Employees":          "Non-Compete / Non-Solicitation",
        "Non-Disparagement":                "General / Miscellaneous",
        "Termination For Convenience":      "Termination",
        "Change Of Control":                "Assignment",
        "Anti-Assignment":                  "Assignment",
        "Revenue/Profit Sharing":           "Payment / Compensation",
        "Price Restrictions":               "Payment / Compensation",
        "Minimum Commitment":               "Payment / Compensation",
        "Volume Restriction":               "Payment / Compensation",
        "Ip Ownership Assignment":          "Intellectual Property",
        "Joint Ip Ownership":               "Intellectual Property",
        "License Grant":                    "Intellectual Property",
        "Non-Transferable License":         "Intellectual Property",
        "Affiliate License-Licensor":       "Intellectual Property",
        "Affiliate License-Licensee":       "Intellectual Property",
        "Unlimited/All-You-Can-Eat License":"Intellectual Property",
        "Irrevocable Or Perpetual License": "Intellectual Property",
        "Source Code Escrow":               "Intellectual Property",
        "Post-Termination Services":        "Termination",
        "Audit Rights":                     "General / Miscellaneous",
        "Uncapped Liability":               "Limitation of Liability",
        "Cap On Liability":                 "Limitation of Liability",
        "Liquidated Damages":               "Indemnification",
        "Warranty Duration":                "Warranty / Representations",
        "Insurance":                        "Indemnification",
        "Covenant Not To Sue":              "General / Miscellaneous",
        "Third Party Beneficiary":          "General / Miscellaneous",
    }

    rows = []
    for item in train_data:
        context  = item.get("context", "")
        question = item.get("question", "")
        answers  = item.get("answers", {})

        if not context or len(context) < 50:
            continue

        # Map question → label
        label = "General / Miscellaneous"
        for cuad_key, our_label in CUAD_LABEL_MAP.items():
            if cuad_key.lower() in question.lower():
                label = our_label
                break

        # Use answer text if available, else use context snippet
        answer_texts = answers.get("text", [])
        if answer_texts:
            text = answer_texts[0]
        else:
            text = context[:800]

        if len(text.strip()) > 30:
            rows.append({"text": text.strip(), "label": label})

    df = pd.DataFrame(rows)
    print(f"[Data] Built {len(df)} training samples across {df['label'].nunique()} labels")
    print(df["label"].value_counts().to_string())
    return df


def build_synthetic_dataset():
    """
    Fallback: small synthetic dataset when CUAD download fails.
    Good enough to test the training pipeline.
    """
    print("[Data] Building synthetic training dataset …")
    samples = [
        # Confidentiality
        ("Each party agrees to keep all information received from the other party strictly confidential and not to disclose it to any third party without prior written consent.", "Confidentiality / NDA"),
        ("The receiving party shall not disclose, publish, or disseminate Confidential Information to anyone other than its employees who have a need to know.", "Confidentiality / NDA"),
        ("All non-public information shared between the parties shall be treated as confidential for a period of five years from the date of disclosure.", "Confidentiality / NDA"),

        # Termination
        ("Either party may terminate this Agreement upon thirty (30) days written notice to the other party.", "Termination"),
        ("This Agreement shall terminate immediately upon written notice if either party becomes insolvent or files for bankruptcy.", "Termination"),
        ("The Company reserves the right to terminate this contract for cause with immediate effect upon breach of material terms.", "Termination"),

        # Indemnification
        ("Each party shall indemnify, defend, and hold harmless the other party from any claims, damages, or liabilities arising from its negligence.", "Indemnification"),
        ("The Service Provider shall indemnify the Client against all third-party claims arising out of the performance of services under this Agreement.", "Indemnification"),

        # Arbitration
        ("Any dispute arising out of or relating to this Agreement shall be resolved by binding arbitration under the rules of the American Arbitration Association.", "Arbitration / Dispute Resolution"),
        ("The parties agree to resolve all disputes through mediation before pursuing arbitration or litigation.", "Arbitration / Dispute Resolution"),

        # Governing Law
        ("This Agreement shall be governed by and construed in accordance with the laws of the State of California.", "Governing Law"),
        ("The parties agree that this contract is subject to the laws of England and Wales.", "Governing Law"),

        # Intellectual Property
        ("All intellectual property created by the Contractor during the term of this Agreement shall be the sole property of the Client.", "Intellectual Property"),
        ("The Company grants a non-exclusive, non-transferable license to use the software for the duration of this Agreement.", "Intellectual Property"),

        # Payment
        ("The Client agrees to pay the Service Provider a monthly fee of USD 10,000 within 30 days of invoice.", "Payment / Compensation"),
        ("All payments are due within fifteen (15) days of the invoice date. Late payments shall accrue interest at 1.5% per month.", "Payment / Compensation"),

        # Limitation of Liability
        ("In no event shall either party be liable for indirect, incidental, or consequential damages.", "Limitation of Liability"),
        ("The total liability of either party shall not exceed the total amount paid under this Agreement in the preceding twelve months.", "Limitation of Liability"),

        # Warranty
        ("The Service Provider warrants that all services will be performed in a professional manner consistent with industry standards.", "Warranty / Representations"),
        ("Each party represents and warrants that it has full authority to enter into this Agreement.", "Warranty / Representations"),

        # Assignment
        ("Neither party may assign this Agreement without the prior written consent of the other party.", "Assignment"),
        ("This Agreement shall be binding upon and inure to the benefit of the parties and their permitted successors and assigns.", "Assignment"),

        # Force Majeure
        ("Neither party shall be liable for delays caused by circumstances beyond their reasonable control, including acts of God, war, or natural disasters.", "Force Majeure"),
        ("Force majeure events include floods, earthquakes, pandemics, government actions, and other events outside the parties' control.", "Force Majeure"),

        # Non-Compete
        ("The employee agrees not to engage in any business that competes with the Company for a period of two years following termination.", "Non-Compete / Non-Solicitation"),
        ("During the term and for one year thereafter, neither party shall solicit the other's employees.", "Non-Compete / Non-Solicitation"),

        # Renewal
        ("This Agreement shall commence on the Effective Date and continue for one (1) year, automatically renewing unless terminated.", "Renewal / Term"),
        ("The initial term of this Agreement is three years. Upon expiration, it shall renew for successive one-year periods.", "Renewal / Term"),

        # Notice
        ("All notices under this Agreement shall be in writing and delivered by email or certified mail to the addresses specified herein.", "Notice"),
        ("Any notice required shall be deemed effective upon receipt if delivered by hand or three days after mailing.", "Notice"),

        # Amendment
        ("This Agreement may not be amended except by a written instrument signed by authorized representatives of both parties.", "Amendment / Modification"),
        ("No modification of this Agreement shall be effective unless made in writing and duly executed by both parties.", "Amendment / Modification"),

        # General
        ("This Agreement constitutes the entire agreement between the parties and supersedes all prior negotiations and understandings.", "General / Miscellaneous"),
        ("If any provision of this Agreement is found to be unenforceable, the remaining provisions shall continue in full force.", "General / Miscellaneous"),
        ("The parties are independent contractors and nothing in this Agreement creates any partnership or joint venture.", "General / Miscellaneous"),
    ]

    df = pd.DataFrame(samples, columns=["text", "label"])
    # Augment with slight variations
    augmented = []
    for _, row in df.iterrows():
        augmented.append(row)
        # Add a slightly modified version
        modified = row["text"].replace("shall", "will").replace("party", "Party")
        augmented.append({"text": modified, "label": row["label"]})
    df = pd.DataFrame(augmented).drop_duplicates(subset=["text"])
    print(f"[Data] Synthetic dataset: {len(df)} samples")
    return df


# ─────────────────────────────────────────────────────────────────────────────
# STEP 2 — Train
# ─────────────────────────────────────────────────────────────────────────────

def train(df: pd.DataFrame, epochs: int = 3, use_gpu: bool = True):
    import torch
    from transformers import (
        AutoTokenizer,
        AutoModelForSequenceClassification,
        TrainingArguments,
        Trainer,
        DataCollatorWithPadding,
    )
    from datasets import Dataset
    from sklearn.metrics import accuracy_score, classification_report

    device = "cuda" if (torch.cuda.is_available() and use_gpu) else "cpu"
    print(f"[Train] Using device: {device}")

    # Map labels to IDs
    df["label_id"] = df["label"].map(LABEL2ID).fillna(len(CLAUSE_LABELS) - 1).astype(int)

    # Tokenizer
    print(f"[Train] Loading tokenizer: {MODEL_NAME}")
    tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

    def tokenize_fn(batch):
        return tokenizer(
            batch["text"],
            truncation=True,
            padding="max_length",
            max_length=256,
        )

    # Dataset
    dataset = Dataset.from_pandas(df[["text", "label_id"]].rename(columns={"label_id": "labels"}))
    dataset = dataset.map(tokenize_fn, batched=True)
    dataset.set_format("torch", columns=["input_ids", "attention_mask", "labels"])

    split = dataset.train_test_split(test_size=0.15, seed=42)

    # Model
    print("[Train] Loading Legal-BERT model …")
    model = AutoModelForSequenceClassification.from_pretrained(
        MODEL_NAME,
        num_labels=len(CLAUSE_LABELS),
        id2label=ID2LABEL,
        label2id=LABEL2ID,
        ignore_mismatched_sizes=True,
    )

    # Training arguments
    MODEL_DIR.mkdir(parents=True, exist_ok=True)
    args = TrainingArguments(
        output_dir=str(MODEL_DIR),
        num_train_epochs=epochs,
        per_device_train_batch_size=8,
        per_device_eval_batch_size=8,
        warmup_steps=50,
        weight_decay=0.01,
        evaluation_strategy="epoch",
        save_strategy="epoch",
        load_best_model_at_end=True,
        metric_for_best_model="accuracy",
        logging_steps=10,
        fp16=(device == "cuda"),
        no_cuda=(device == "cpu"),
        report_to="none",
    )

    def compute_metrics(pred):
        labels = pred.label_ids
        preds  = pred.predictions.argmax(-1)
        acc    = accuracy_score(labels, preds)
        return {"accuracy": acc}

    # Trainer
    trainer = Trainer(
        model=model,
        args=args,
        train_dataset=split["train"],
        eval_dataset=split["test"],
        tokenizer=tokenizer,
        data_collator=DataCollatorWithPadding(tokenizer),
        compute_metrics=compute_metrics,
    )

    print("[Train] Starting training …")
    trainer.train()

    # Evaluate
    print("\n[Eval] Running evaluation …")
    preds_output = trainer.predict(split["test"])
    y_pred = preds_output.predictions.argmax(-1)
    y_true = preds_output.label_ids

    print("\n" + "═" * 60)
    print("CLASSIFICATION REPORT")
    print("═" * 60)
    print(classification_report(
        y_true, y_pred,
        target_names=[ID2LABEL[i] for i in range(len(CLAUSE_LABELS))],
        zero_division=0,
    ))

    acc = accuracy_score(y_true, y_pred)
    print(f"\n✅ Final Accuracy: {acc*100:.2f}%")

    # Save
    model.save_pretrained(str(MODEL_DIR))
    tokenizer.save_pretrained(str(MODEL_DIR))

    # Save label map
    with open(MODEL_DIR / "label_map.json", "w") as f:
        json.dump({"label2id": LABEL2ID, "id2label": ID2LABEL}, f, indent=2)

    print(f"\n✅ Model saved to: {MODEL_DIR}")
    print("   VakeelAI will automatically use this model on next startup.")
    return acc


# ─────────────────────────────────────────────────────────────────────────────
# MAIN
# ─────────────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description="Train VakeelAI Clause Classifier")
    parser.add_argument("--epochs",    type=int,  default=3,    help="Training epochs (default: 3)")
    parser.add_argument("--synthetic", action="store_true",     help="Use synthetic data (no internet needed)")
    parser.add_argument("--no-gpu",    action="store_true",     help="Force CPU training")
    args = parser.parse_args()

    print("═" * 60)
    print("  VakeelAI — BERT Clause Classifier Training")
    print("═" * 60)

    # Build dataset
    if args.synthetic:
        df = build_synthetic_dataset()
    else:
        try:
            df = build_dataset_from_cuad()
        except Exception as e:
            print(f"[Warning] CUAD download failed ({e}). Using synthetic data.")
            df = build_synthetic_dataset()

    # Save training data CSV for reference
    DATA_DIR.mkdir(parents=True, exist_ok=True)
    csv_path = DATA_DIR / "training_data.csv"
    df.to_csv(csv_path, index=False)
    print(f"[Data] Saved training data to {csv_path}")

    # Train
    accuracy = train(df, epochs=args.epochs, use_gpu=not args.no_gpu)

    print("\n" + "═" * 60)
    print(f"  Training complete!  Accuracy: {accuracy*100:.1f}%")
    print("  Run: python run.py  to start VakeelAI")
    print("═" * 60)
