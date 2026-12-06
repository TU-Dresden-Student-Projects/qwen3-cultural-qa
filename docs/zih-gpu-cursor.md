# Cursor with a ZIH GPU

Use this setup for the CUDA baseline on Capella or Alpha. The steps adapt the [verified CPU-only Visualization setup](zih-visualization-cursor.md). This GPU workflow still needs an end-to-end test.

## GPU clusters for this project

- **Alpha → Normal:** one NVIDIA A100 with 40 GiB VRAM, 6 CPU cores, and 61,872 MB system RAM.
- **Capella → Normal:** one NVIDIA H100 with 94 GiB VRAM, 14 CPU cores, and 188,118 MB system RAM.

Choose **Normal** for a full GPU. The **Interactive** presets use GPU slices.

<details>
<summary>Open OnDemand profile screenshots</summary>

These screenshots were captured during maintenance and show the profile choices.

**Alpha**

![Alpha Open OnDemand GPU profiles](images/zih-alpha-profiles.png)

**Capella**

![Capella Open OnDemand GPU profiles](images/zih-capella-profiles.png)

</details>

1. **Launch JupyterLab.** Connect to the TU Dresden VPN. In [Open OnDemand](https://ood.hpc.tu-dresden.de), select Alpha or Capella, the course project, **Python Environment**, and a short runtime. From the running session card, use **Connect to Jupyter**.

   In the browser's JupyterLab, choose **File → New → Terminal** and run:

   ```bash
   hostname -f
   jupyter server list
   ```

   Use the hostname from the first command as the tunnel destination. From the second command, take the port and the URL base path. The path after the port (for example, `/node/vis1/15211/`) must also be present in Cursor's localhost URL. Keep any token private.

2. **Connect Cursor.** Open the session card’s **Session ID** link and look for the session password in `connection.yml`. Keep it private. From a Mac terminal, run the tunnel command below with the current values. Leave it open. In Cursor, open the local notebook and choose **Existing Jupyter Server**. Enter `http://127.0.0.1:8946/` plus the base path Jupyter reported, such as `node/<node>/<port>/`. Use the session password when prompted and select the remote Python kernel. If Jupyter does not expose a usable session credential or the tunnel is unavailable, run the notebook in Open OnDemand JupyterLab.
3. **Verify before loading Qwen3.** Reuse the ZIH clone and course files from the [Visualization guide](zih-visualization-cursor.md#cursor-with-zih-visualization). Set the kernel’s working directory and check CUDA in a scratch cell. If the GPU check passes, proceed with the [baseline and training workflow](model-training.md). Cancel the test session in Open OnDemand when finished, then close the tunnel.

```bash
ssh -N -o ExitOnForwardFailure=yes \
  -L '127.0.0.1:8946:<compute-host>:<port>' \
  'meri317i@login1.zih.tu-dresden.de'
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
