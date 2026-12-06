# Model training on ZIH

For the verified CPU-only Cursor connection, see the [Visualization setup](zih-visualization-cursor.md). Use Barnard for CPU preparation when available, and Capella or Alpha with a full GPU for the CUDA baseline and fine-tuning. See the separate [GPU connection guide](zih-gpu-cursor.md) for Cursor setup on Capella or Alpha. That connection still needs an end-to-end test.

Fine-tune [Qwen3-8B-Base](https://huggingface.co/Qwen/Qwen3-8B-Base) on TU Dresden ZIH for multiple-choice and short-answer Cultural QA. The training method and final GPU requirements are open.

```mermaid
flowchart LR
    A["Course data"] --> B["Split by question template"]
    B --> C["Fine-tune on ZIH"]
    B --> D["Hold out dev questions"]
    C --> E["Score baseline and tuned model"]
    D --> E
    E --> F["Export checkpoint"]
```

1. **Start on ZIH.** In [Open OnDemand](https://ood.hpc.tu-dresden.de), select your course project and launch a short JupyterLab session. Start with **Alpha → Normal** (one full A100, 40 GiB VRAM) or **Capella → Normal** (one full H100, 94 GiB VRAM). Check the project’s GPU-hour quota with the course administrator. Use a ZIH workspace for datasets, caches, checkpoints, and logs.
2. **Prepare the split and baseline.** Get the datasets and dev key from the course materials. Run the split command below, then use [the starter notebook](../base_model.ipynb) to record baseline MCQ and short-answer scores on the dev split.
3. **Fine-tune and evaluate.** Train on the two CSVs produced by the split command. Test a small run to measure memory and step time before sizing a longer Slurm job. Compare the tuned model with the baseline on the same dev split. Keep separate scores, the training settings, and the checkpoint. Short answers should be in English.

```bash
python split_train.py train_dataset_mcq.csv train_dataset_saq.csv
python score.py --key dev/dev_key.json --mcq mcq_prediction.tsv --saq saq_prediction.tsv
```

The scorer expects the two prediction files from your run. Export the checkpoint before workspace expiry. [Model hosting guide](model-hosting.md)

[Open OnDemand profiles](https://doc.hpc.tu-dresden.de/access/openondemand/) · [GPU hardware](https://doc.hpc.tu-dresden.de/jobs_and_resources/hardware_overview/) · [Slurm GPU examples](https://doc.hpc.tu-dresden.de/jobs_and_resources/slurm_examples_with_gpu/) · [ZIH workspaces](https://doc.hpc.tu-dresden.de/data_lifecycle/workspaces/) · [Project accounting](https://doc.hpc.tu-dresden.de/application/project_management/)
