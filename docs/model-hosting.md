# Model hosting for the portfolio demo

Deploy the fine-tuned model for a short demo, record both question formats, and stop the deployment. The hosting provider is open.

```mermaid
flowchart LR
    A["ZIH checkpoint"] --> B["Hugging Face model repo"]
    B --> C["Temporary GPU runtime"]
    C <--> D["Gradio demo"]
    D --> E["Record video"]
    E --> F["Stop deployment"]
```

1. **Save the model.** Export the checkpoint, configuration, and tokenizer to a private Hugging Face model repo. For LoRA, store the adapter and record the exact base model revision. Confirm course rules before sharing weights publicly. Keep datasets, answer keys, and credentials out of the public demo.
2. **Choose a runtime.** Use the checkpoint's original precision. The BF16 weights take about 16 GB before runtime overhead.
   - **ZIH:** Run the model and Gradio during one short course GPU session.
   - **Hugging Face ZeroGPU:** Host Gradio in a personal Space. Eligible free accounts can host two ZeroGPU Spaces and have a five-minute daily GPU quota. Its default 48 GB GPU is a starting point for the BF16 demo.
   - **Modal:** Run a Python inference backend that loads from Hugging Face or a Modal Volume. Try a 24 GB L4 for short inputs at low concurrency. Starter includes $30 per month in compute credit. The L4 is about $0.80 per running hour, plus CPU and RAM. Pricing and quotas were checked on 6 December 2026.
3. **Verify and record.** For a cloud demo, start from a fresh instance and confirm that it loads the checkpoint independently of ZIH. Record one four-option MCQ and one short English answer using shareable questions. Stop the GPU deployment. Keep the video, repo link, and dev-set scores for the portfolio.

[Qwen3-8B-Base](https://huggingface.co/Qwen/Qwen3-8B-Base) · [Hugging Face model uploads](https://huggingface.co/docs/hub/models-uploading) · [ZeroGPU](https://huggingface.co/docs/hub/spaces-zerogpu) · [Modal GPU setup](https://modal.com/docs/guide/gpu) · [Modal pricing](https://modal.com/pricing) · [ZIH inference](https://doc.hpc.tu-dresden.de/software/llm_inference/)
