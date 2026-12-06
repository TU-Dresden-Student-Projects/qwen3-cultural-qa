# Cursor with a ZIH GPU

Use this setup for the CUDA baseline on Capella or Alpha. The steps adapt the [verified CPU-only Visualization setup](zih-visualization-cursor.md). This GPU workflow still needs an end-to-end test.

1. **Request a full GPU.** Connect to the TU Dresden VPN. In [Open OnDemand](https://ood.hpc.tu-dresden.de), launch **JupyterLab → Capella → Normal** (one H100, 94 GiB VRAM) or **Alpha → Normal** (one A100, 40 GiB VRAM). Select the course project, **Python Environment**, and a short runtime for the first check. The Interactive presets use GPU slices. In the running session, open a JupyterLab terminal and run `hostname -f` and `jupyter server list` to get the compute hostname, port, and server base path.
2. **Connect Cursor.** Open the session card’s **Session ID** link and look for the session password in `connection.yml`. Keep it private. From a Mac terminal, run the tunnel command below with the current values. Leave it open. In Cursor, open the local notebook and choose **Existing Jupyter Server**. Enter `http://127.0.0.1:8946/` plus the base path Jupyter reported, such as `node/<node>/<port>/`. Use the session password when prompted and select the remote Python kernel. If Jupyter does not expose a usable session credential or the tunnel is unavailable, run the notebook in Open OnDemand JupyterLab.
3. **Verify before loading Qwen3.** Reuse the ZIH clone and course files from the [Visualization guide](zih-visualization-cursor.md#cursor-with-zih-visualization). Set the kernel’s working directory and check CUDA in a scratch cell. If the GPU check passes, proceed with the [baseline and training workflow](model-training.md). Cancel the test session in Open OnDemand when finished, then close the tunnel.

```bash
ssh -N -o ExitOnForwardFailure=yes \
  -L '127.0.0.1:8946:<compute-host>:<port>' \
  '<zih-username>@login1.zih.tu-dresden.de'
```

```python
import os
import socket
from pathlib import Path

import torch

os.chdir(Path.home() / "qwen3-cultural-qa")
print(socket.gethostname())
assert torch.cuda.is_available(), "This kernel cannot see a CUDA GPU."
print(torch.cuda.get_device_name(0))
```

[Open OnDemand profiles](https://doc.hpc.tu-dresden.de/access/openondemand/) · [GPU hardware](https://doc.hpc.tu-dresden.de/jobs_and_resources/hardware_overview/) · [ZIH JupyterLab](https://doc.hpc.tu-dresden.de/access/jupyterlab/)
