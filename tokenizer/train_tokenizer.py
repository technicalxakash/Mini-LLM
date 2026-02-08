import sentencepiece as spm

spm.SentencePieceTrainer.train(
    input='../data/processed/train.txt',
    model_prefix='tokenizer',
    vocab_size=8000
)
