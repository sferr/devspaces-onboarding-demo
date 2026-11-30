# OpenShift Dev Spaces — Developer Onboarding Demo

A zero-setup cloud developer workspace demo for **Red Hat OpenShift Dev Spaces**. Any developer with an OpenShift account clicks one link, logs in, and receives a pre-configured browser IDE + terminal + tools (`python3`, `oc`, `git`) ready to run, edit, test, and deploy in under a minute.

---

## 1-Click Developer Onboarding

[![Open in OpenShift Dev Spaces](https://img.shields.io/badge/Open%20in-OpenShift%20Dev%20Spaces-ee0000?logo=redhatopenshift&logoColor=white)](https://devspaces.apps.ocp.40-233-86-170.nip.io/#https://github.com/sferr/devspaces-onboarding-demo)

Direct launch link:
```text
https://devspaces.apps.ocp.40-233-86-170.nip.io/#https://github.com/sferr/devspaces-onboarding-demo
```

---

## Live 5-Minute Demo Walkthrough

1. **Click the launch link above** and sign in with a developer account (e.g., `dev1` — not `kubeadmin`).
2. **Automatic Workspace Provisioning:** OpenShift Dev Spaces reads [`devfile.yaml`](devfile.yaml), provisions a `dev-tools` pod using `quay.io/devfile/universal-developer-image:ubi9-latest`, clones this repo, and opens VS Code in the browser.
3. **Start the App:** Open the Command Palette (`Ctrl+Shift+P` / `F1`) → **Tasks: Run Task** → **`1. Run Dev Server (Port 8080)`**.
4. **Open Live Preview URL:** Click **Open in Browser** on the port `8080` (`web-preview`) notification to view your private workspace's HTTPS dashboard.
5. **Live Edit & Verify:**
   - Open [`app.py`](app.py) and change `WELCOME_BANNER` or `DEVELOPER_NAME`.
   - Restart the dev server task (`Ctrl+C` in the task terminal, re-run task) and refresh the preview tab.
6. **Run Automated Tests:** Run task **`2. Run Unit Tests`** (`python3 -m unittest discover -s tests -v`).
7. **Ship Straight to OpenShift (Optional):** Run task **`4. Build & Deploy App to OpenShift`** to build the multi-arch `Containerfile` in your developer namespace and expose a public TLS `Route`.

---

## What's Inside

| File | Purpose |
| :--- | :--- |
| `devfile.yaml` | Declarative DevWorkspace definition (UDI tools image, public HTTPS `8080` endpoint, 1-click tasks) |
| `app.py` | Zero-dependency Python 3 web dashboard + `/api/health` and `/api/info` endpoints |
| `tests/test_app.py` | Standard-library `unittest` suite |
| `Containerfile` | Multi-arch UBI 9 Python 3.12 container definition |
| `k8s/openshift-build.yaml` | OpenShift `ImageStream`, `BuildConfig`, `Deployment`, `Service`, and TLS `Route` |

---

## Local Verification

```bash
python3 -m unittest discover -s tests -v
python3 app.py
```
