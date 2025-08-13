#!/bin/bash

set -e  # Exit on error

MODEL_DIR="/models"

download_model() {
    local repo=$1
    local path="$MODEL_DIR/$2"
    
    echo "Downloading $repo to $path..."
    python -c "
from transformers import AutoModelForSequenceClassification, AutoTokenizer;
model = AutoModelForSequenceClassification.from_pretrained('$repo');
tokenizer = AutoTokenizer.from_pretrained('$repo');
model.save_pretrained('$path');
tokenizer.save_pretrained('$path');
"
}

mkdir -p "$MODEL_DIR"

# Download all required models
download_model "tabularisai/multilingual-sentiment-analysis" "multilingual-sentiment-analysis"
# download_model "facebook/nllb-200-distilled-600M" "nllb-200-distilled-600M"
# download_model "suno/bark-small" "bark-small"

echo "All models downloaded successfully!"