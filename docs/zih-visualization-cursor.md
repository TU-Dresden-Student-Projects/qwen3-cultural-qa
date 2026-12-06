# Cursor with ZIH Visualization

Verified on 6 December 2026 with a CPU-only Open OnDemand session. Cursor ran a Python cell on the Visualization node and found all eight baseline files. Use the separate [model training guide](model-training.md) for future GPU runs.

```mermaid
flowchart LR
    A["Local notebook in Cursor"] --> B["SSH tunnel on Mac"]
    B --> C["JupyterLab on ZIH Visualization"]
    C --> D["Code and course data in ZIH home"]
```

1. **Launch JupyterLab.** Connect to the TU Dresden VPN. In [Open OnDemand](https://ood.hpc.tu-dresden.de), choose **JupyterLab → Visualization → Python Environment**, a small CPU profile, and a short runtime. From the running session card, use **Connect to Jupyter**.

   In the browser's JupyterLab, choose **File → New → Terminal** and run:

   ```bash
   hostname -f
   jupyter server list
   ```

   Use the hostname from the first command as the tunnel destination. From the second command, take the port and the URL base path. The path after the port (for example, `/node/vis1/15211/`) must also be present in Cursor's localhost URL. Keep any token private.

2. **Connect Cursor.** Open the session card’s **Session ID** link and find `connection.yml` in the output folder. Keep its session password private. Run the command below in a **Mac terminal**, updating the example hostname and port if your session reports different values. Leave the tunnel open. In Cursor, open the local notebook and select **Existing Jupyter Server**. The verified session used `http://127.0.0.1:8946/node/vis1/15211/`. For a new session, use its reported base path. Enter the session password from `connection.yml` and choose **Python 3 (ipykernel)**.
3. **Set up remote files once.** In the **ZIH JupyterLab terminal**, clone the GitHub repo into your ZIH home directory if it is absent. In JupyterLab’s file browser, upload the course CSVs into that clone and the three development files into its `dev/` subfolder. The clone supplies `score.py`. Keep the course files in ZIH storage. Later sessions can reuse them, and notebook edits stay on your Mac.

```bash
# Mac terminal. Example from the verified Visualization session.
ssh -N -o ExitOnForwardFailure=yes \
  -L '127.0.0.1:8946:vis1.barnard.hpc.tu-dresden.de:15211' \
  'meri317i@login1.zih.tu-dresden.de'

# ZIH JupyterLab terminal. Run once if the clone is absent.
cd ~
git clone https://github.com/TU-Dresden-Student-Projects/qwen3-cultural-qa.git
```

Run this in Cursor after connecting or restarting the kernel. Expect the Visualization hostname and an empty missing-files list.

```python
import os
import socket
from pathlib import Path

os.chdir(Path.home() / "qwen3-cultural-qa")
required = [
    "train_dataset_mcq.csv", "train_dataset_saq.csv",
    "test_dataset_mcq.csv", "test_dataset_saq.csv",
    "score.py", "dev/dev_mcq.csv", "dev/dev_saq.csv", "dev/dev_key.json",
]
print(socket.gethostname())
print("Missing files:", [name for name in required if not Path(name).is_file()])
```

Use Open OnDemand to cancel the session when finished, then close the SSH tunnel. [ZIH Open OnDemand](https://doc.hpc.tu-dresden.de/access/openondemand/) · [ZIH JupyterLab](https://doc.hpc.tu-dresden.de/access/jupyterlab/)
